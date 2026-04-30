"""Operator-facing budget preflight for generate-ad external API calls."""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Mapping

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.orchestration import evaluate_budget  # noqa: E402
from lib.pipeline_state import PipelineState  # noqa: E402

EXIT_OK = 0
EXIT_RUNTIME = 1
EXIT_MISSING = 2
EXIT_BLOCKED = 3

DEFAULT_PROVIDER_TARGETS: dict[str, tuple[Decimal, Decimal]] = {
    "apify": (Decimal("14.00"), Decimal("25.00")),
    "gemini": (Decimal("1.00"), Decimal("5.00")),
    "wavespeed": (Decimal("25.00"), Decimal("50.00")),
}


def _parse_allow_overrun(value: str | None) -> Mapping[str, Decimal]:
    if not value:
        return {}
    if ":" not in value:
        raise ValueError("--allow-overrun must be provider:usd")
    provider, raw = value.split(":", 1)
    if not provider:
        raise ValueError("--allow-overrun provider is empty")
    try:
        amount = Decimal(raw)
    except InvalidOperation as exc:
        raise ValueError("--allow-overrun usd is invalid") from exc
    return {provider: amount}


def _phase_costs(workspace: Path) -> dict[str, Decimal]:
    state = PipelineState.read(workspace)
    phases = state.data.get("phases") or {}
    costs: dict[str, Decimal] = {}
    for phase, data in phases.items():
        if isinstance(data, dict):
            costs[phase] = Decimal(str(data.get("cost_usd", "0.0000")))
    return costs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="external_budget_guard")
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--provider", required=True)
    parser.add_argument("--phase", required=True)
    parser.add_argument("--amount-usd", required=True)
    parser.add_argument("--target-usd", default=None)
    parser.add_argument("--hard-cap-usd", default=None)
    parser.add_argument("--campaign-hard-cap-usd", default="50.00")
    parser.add_argument("--allow-overrun", default=None)
    parser.add_argument("--event-type", default=None)
    args = parser.parse_args(argv)

    if not args.workspace.exists() or not (args.workspace / "pipeline_state.json").exists():
        print(f"workspace missing or invalid: {args.workspace}", file=sys.stderr)
        return EXIT_MISSING

    try:
        amount = Decimal(str(args.amount_usd))
        defaults = DEFAULT_PROVIDER_TARGETS.get(args.provider, (Decimal("10.00"), Decimal("12.00")))
        target = Decimal(str(args.target_usd)) if args.target_usd is not None else defaults[0]
        hard_cap = Decimal(str(args.hard_cap_usd)) if args.hard_cap_usd is not None else defaults[1]
        campaign_hard_cap = Decimal(str(args.campaign_hard_cap_usd))
        allow_overrun = _parse_allow_overrun(args.allow_overrun)
        costs = _phase_costs(args.workspace)
    except Exception as exc:  # noqa: BLE001 - CLI boundary
        print(f"runtime: {exc}", file=sys.stderr)
        return EXIT_RUNTIME

    current = costs.get(args.phase, Decimal("0.0000"))
    campaign_current = sum(costs.values(), Decimal("0.0000"))
    decision = evaluate_budget(
        provider=args.provider,
        current_usd=current,
        amount_usd=amount,
        target_usd=target,
        hard_cap_usd=hard_cap,
        campaign_current_usd=campaign_current,
        campaign_hard_cap_usd=campaign_hard_cap,
        allow_overrun=allow_overrun,
        event_type=args.event_type,
    )
    print(json.dumps(asdict(decision), ensure_ascii=False, sort_keys=True))
    return EXIT_BLOCKED if decision.status == "block" else EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
