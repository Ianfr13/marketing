#!/usr/bin/env python3
"""Read-only metrics CLI."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Make lib importable
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lib.metrics import compute


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="pipeline_metrics.py")
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--format", choices=["json", "text"], default="text")
    args = parser.parse_args(argv)
    m = compute(args.workspace)
    if args.format == "json":
        print(json.dumps(m, indent=2))
    else:
        print(f"discrepancy_rate: {m['discrepancy_rate']:.2%}")
        print(f"retry_rate:       {m['retry_rate']:.2f}")
        print(f"fallback_rate:    {m['fallback_rate']:.2%}")
        for phase, cost in m["cost_per_phase"].items():
            print(f"cost_{phase}: ${cost}")
        for phase, lat in m["latency"].items():
            print(f"latency_{phase}: p50={lat['p50']:.1f}s p95={lat['p95']:.1f}s p99={lat['p99']:.1f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
