from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

import yaml


SKILL_ROOT = Path(__file__).parents[1]
REPO_ROOT = next(
    parent for parent in SKILL_ROOT.parents if (parent / ".claude-plugin").is_dir()
)
SKILL_PATH = SKILL_ROOT / "SKILL.md"
OPENAI_PATH = SKILL_ROOT / "agents" / "openai.yaml"
MANIFEST_PATH = REPO_ROOT / ".claude-plugin" / "plugin.json"
README_PATH = REPO_ROOT / "README.md"
README_ZH_PATH = REPO_ROOT / "README.zh-CN.md"


def _frontmatter(path: Path) -> dict[str, object]:
    match = re.match(
        r"\A---\s*\n(.*?)\n---(?:\s*\n|\Z)",
        path.read_text(encoding="utf-8"),
        re.DOTALL,
    )
    if match is None:
        raise AssertionError(f"{path} has no YAML frontmatter")
    value = yaml.safe_load(match.group(1))
    if not isinstance(value, dict):
        raise AssertionError(f"{path} frontmatter is not an object")
    return value


class SkillContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.skill = SKILL_PATH.read_text(encoding="utf-8")

    def test_metadata_agent_and_plugin_registration(self) -> None:
        metadata = _frontmatter(SKILL_PATH)
        self.assertEqual(metadata["name"], "code-review")
        self.assertIn("review", str(metadata["description"]).lower())

        agent = yaml.safe_load(OPENAI_PATH.read_text(encoding="utf-8"))
        interface = agent["interface"]
        self.assertEqual(interface["display_name"], "Code Review")
        self.assertIn("$code-review", interface["default_prompt"])
        self.assertTrue(25 <= len(interface["short_description"]) <= 64)

        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        self.assertEqual(
            manifest["skills"].count("./skills/engineering/code-review"), 1
        )

    def test_readmes_list_code_review(self) -> None:
        for path in (README_PATH, README_ZH_PATH):
            text = path.read_text(encoding="utf-8")
            self.assertIn("[code-review](./skills/engineering/code-review/)", text)

    def test_workflow_resolves_scope_and_verifies_findings(self) -> None:
        for step in (
            "### Step 1: Understand the changes",
            "### Step 2: Build a review plan",
            "### Step 3: Delegate independent reviews",
            "### Step 4: Challenge the findings",
            "### Step 5: Produce the report",
        ):
            self.assertIn(step, self.skill)
        self.assertIn("Do not report a finding unless you can provide concrete code evidence", self.skill)
        self.assertIn("Reject findings based only on speculation", self.skill)
        self.assertIn("If the review scope cannot be determined", self.skill)

    def test_review_is_read_only_and_honest(self) -> None:
        self.assertIn("Do not modify application code", self.skill)
        self.assertIn("Do not invent bugs", self.skill)
        self.assertIn("Do not treat style preferences as correctness defects", self.skill)
        self.assertIn(
            "Never claim a test passed unless you actually ran it", self.skill
        )

    def test_findings_include_severity_evidence_and_fix(self) -> None:
        for required in (
            "Severity: Critical / High / Medium / Low",
            "File and line number",
            "The problematic behavior",
            "A concrete failure scenario",
            "Why it matters",
            "A suggested fix",
        ):
            self.assertIn(required, self.skill)

    def test_report_template_is_present(self) -> None:
        for heading in (
            "### Summary",
            "### Findings",
            "### Suggestions",
            "### What Looks Good",
            "### Verdict",
        ):
            self.assertIn(heading, self.skill)


if __name__ == "__main__":
    unittest.main()
