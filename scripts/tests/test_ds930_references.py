"""Structural regression checks, not a claim of operational compliance."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROMPTS = "DS930-PROMPTS.md"
CHECKLISTS = "DS930-CHECKLISTS.md"


def test_all_prompt_cards_have_unique_ordered_ids_and_mapping():
    data = (ROOT / "docs" / PROMPTS).read_text(encoding="utf-8")
    assert re.findall(r"^## P(\d\d) —", data, re.M) == [f"{n:02d}" for n in range(1, 23)]
    assert data.count("**Existing skill:**") == 22
    assert data.count("**Source topic:**") == 22


def test_five_checklists_and_evidence_status_present():
    data = (ROOT / "docs" / CHECKLISTS).read_text(encoding="utf-8")
    assert re.findall(r"^## ([A-E]) —", data, re.M) == list("ABCDE")
    for section in "ABCDE":
        assert re.search(rf"^- \[ \] {section}01", data, re.M)
    assert "PASS / BLOCKED / N/A" in data
    assert "AI-use record" in data


def test_existing_workflows_can_find_the_references():
    skills = ["phase0/setup", "phase1/to-prd", "phase3/tdd", "phase4/diff-review",
              "phase4/cross-review", "playbooks/playbook-new-feature", "phase5/handoff"]
    for rel in skills:
        data = (ROOT / "skills" / rel / "SKILL.md").read_text(encoding="utf-8")
        assert PROMPTS in data, rel
        assert CHECKLISTS in data or rel == "phase3/tdd", rel
