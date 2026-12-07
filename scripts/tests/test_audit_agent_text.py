from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import audit_agent_text as audit


class FrontmatterDescriptionTest(unittest.TestCase):
    def test_plain_value(self) -> None:
        text = "---\nname: x\ndescription: Do a thing.\n---\nbody"
        self.assertEqual(audit._frontmatter_description(text), "Do a thing.")

    def test_quoted_value_keeps_inner_colon(self) -> None:
        text = '---\ndescription: "Do a thing: now."\n---\n'
        self.assertEqual(
            audit._frontmatter_description(text), "Do a thing: now."
        )

    def test_missing_frontmatter(self) -> None:
        self.assertEqual(audit._frontmatter_description("no frontmatter"), "")


class TokenTest(unittest.TestCase):
    def test_empty_text_still_costs_one(self) -> None:
        self.assertEqual(audit._tokens(""), 1)

    def test_more_text_costs_more(self) -> None:
        self.assertGreater(audit._tokens("a" * 100), audit._tokens("a" * 10))


class CodeLinesTest(unittest.TestCase):
    def test_fenced_blocks_are_ignored(self) -> None:
        text = "a\n```\ncode inside\n```\nb\n"
        self.assertEqual(audit._code_lines(text), ["a", "b"])


if __name__ == "__main__":
    unittest.main()
