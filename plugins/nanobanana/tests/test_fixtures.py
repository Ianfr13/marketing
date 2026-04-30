import json
import yaml
from pathlib import Path
from jsonschema import Draft202012Validator, Draft7Validator


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
SCHEMAS = SKILLS / "references" / "schemas"
FIX = Path(__file__).resolve().parent / "fixtures"


def test_copy_bank_minimal_fixture_passes_schema():
    """copy_bank.schema.json migrated to Draft 7 (D6-04, Phase 6)."""
    schema = json.loads((SCHEMAS / "copy_bank.schema.json").read_text())
    data = yaml.safe_load((FIX / "copy_bank.minimal.yaml").read_text())
    Draft7Validator(schema).validate(data)


def test_design_bank_minimal_fixture_passes_schema():
    """design_bank.schema.json migrated to Draft 7 (D7-04, Phase 7)."""
    schema = json.loads((SCHEMAS / "design_bank.schema.json").read_text())
    data = yaml.safe_load((FIX / "design_bank.minimal.yaml").read_text())
    Draft7Validator(schema).validate(data)


def test_context_minimal_fixture_cross_references_resolve():
    """Every criativo's copy_id and design_id appear in the corresponding banks."""
    ctx = yaml.safe_load((FIX / "context.minimal.yaml").read_text())
    copy_bank = yaml.safe_load((FIX / "copy_bank.minimal.yaml").read_text())
    design_bank = yaml.safe_load((FIX / "design_bank.minimal.yaml").read_text())
    copy_ids = {e["id"] for e in copy_bank["entries"]}
    design_ids = {e["id"] for e in design_bank["entries"]}
    for c in ctx["criativos"]:
        assert c["copy_id"] in copy_ids
        assert c["design_id"] in design_ids
