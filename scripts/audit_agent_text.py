#!/usr/bin/env python3
"""Audit agent-facing Markdown: context cost, normative density, and duplicated text.

Always-loaded cost is the sum of enabled SKILL.md descriptions, because those enter
an agent's context before any skill is invoked. Invoked and on-demand text is
reported separately so a large reference file does not masquerade as a fixed cost.
"""

from __future__ import annotations

import argparse
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN_PATH = ROOT / ".claude-plugin" / "plugin.json"
DESCRIPTION_LIMIT = 1024
ALWAYS_BUDGET_TOKENS = 6000

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---", re.DOTALL)
DESCRIPTION_RE = re.compile(r"(?m)^description:\s*(.+)$")
NORMATIVE_RE = re.compile(
    r"\b(MUST|NEVER|ALWAYS|SHOULD|REQUIRED)\b"
    r"|(必须|禁止|务必|应当)"
)


def _frontmatter_description(text: str) -> str:
    match = FRONTMATTER_RE.match(text)
    if match is None:
        return ""
    desc = DESCRIPTION_RE.search(match.group(1))
    if desc is None:
        return ""
    value = desc.group(1).strip()
    if value[:1] in "\"'":
        quote = value[0]
        value = value[1:]
        if quote in value:
            value = value[: value.index(quote)]
    return value


def _tokens(text: str) -> int:
    return max(1, math.ceil(len(text) / 4))


def _enabled_paths() -> set[str]:
    plugin = json.loads(PLUGIN_PATH.read_text(encoding="utf-8"))
    return {path.removeprefix("./") for path in plugin["skills"]}


def _relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def _kind(path: Path, enabled: bool, is_skill: bool) -> str:
    rel = _relative(path)
    if is_skill:
        return "always+invoked" if enabled else "invoked (disabled)"
    if rel.startswith("skills/vendor/"):
        return "vendor reference"
    if rel.startswith(("docs/", "skills/personal/")):
        return "on-demand"
    return "governance"


def _code_lines(text: str) -> list[str]:
    lines: list[str] = []
    in_fence = False
    for raw in text.splitlines():
        if raw.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            lines.append(raw)
    return lines


def _normalize(line: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", line.lower()).strip()


def collect() -> dict:
    enabled = _enabled_paths()
    always = 0
    entries: list[dict] = []
    description_hits: list[dict] = []
    line_owners: dict[str, set[str]] = {}

    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        rel = _relative(path)
        if "/tests/" in rel:
            continue
        text = path.read_text(encoding="utf-8")
        is_skill = path.name == "SKILL.md"
        skill_enabled = is_skill and _relative(path.parent) in enabled
        match = FRONTMATTER_RE.match(text)
        body = text[match.end():] if match else text
        description = _frontmatter_description(text) if is_skill else ""
        if skill_enabled:
            always += _tokens(description)
        if description:
            description_hits.append(
                {"path": rel, "chars": len(description), "enabled": skill_enabled}
            )
        tokens = _tokens(body)
        entries.append(
            {
                "path": rel,
                "kind": _kind(path, skill_enabled, is_skill),
                "words": len(body.split()),
                "tokens": tokens,
                "normative": len(NORMATIVE_RE.findall(body)),
            }
        )
        for line in _code_lines(text):
            if len(line.split()) < 6:
                continue
            key = _normalize(line)
            if len(key) < 20:
                continue
            line_owners.setdefault(key, set()).add(rel)

    duplicates = [
        {"line": key, "files": sorted(owners), "count": len(owners)}
        for key, owners in line_owners.items()
        if len(owners) > 1
    ]
    duplicates.sort(key=lambda item: (-item["count"], item["line"]))

    return {
        "always_loaded_tokens": always,
        "always_budget_tokens": ALWAYS_BUDGET_TOKENS,
        "description_limit": DESCRIPTION_LIMIT,
        "description_violations": [
            hit for hit in description_hits if hit["chars"] > DESCRIPTION_LIMIT
        ],
        "entries": entries,
        "duplicates": duplicates,
    }


def report(data: dict) -> int:
    entries = data["entries"]
    by_kind: dict[str, int] = {}
    for entry in entries:
        by_kind[entry["kind"]] = by_kind.get(entry["kind"], 0) + entry["tokens"]

    print("Agent-facing text audit")
    print("=" * 72)
    print(f"always-loaded (enabled descriptions): {data['always_loaded_tokens']} tokens "
          f"(budget {data['always_budget_tokens']})")
    for kind, tokens in sorted(by_kind.items()):
        print(f"{kind:24s}: {tokens} tokens")
    print()
    print("Largest texts")
    for entry in sorted(entries, key=lambda item: item["tokens"], reverse=True)[:12]:
        print(f"{entry['tokens']:6d} tok  {entry['normative']:4d} rules  {entry['kind']:18s} {entry['path']}")
    print()
    print(f"Duplicated non-code lines: {len(data['duplicates'])}")
    for dup in data["duplicates"][:10]:
        print(f"  x{dup['count']}: {', '.join(dup['files'])} :: {dup['line'][:70]}")
    print()

    failures: list[str] = []
    if data["always_loaded_tokens"] > data["always_budget_tokens"]:
        failures.append(
            f"always-loaded {data['always_loaded_tokens']} > budget {data['always_budget_tokens']}"
        )
    for hit in data["description_violations"]:
        failures.append(f"{hit['path']}: description {hit['chars']} > {data['description_limit']} chars")

    if failures:
        print("FAIL")
        for failure in failures:
            print(f"  {failure}")
        return 1
    print("OK")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit the audit as JSON")
    parser.add_argument("--strict", action="store_true", help="fail on budget violations")
    args = parser.parse_args()
    data = collect()
    if args.json:
        print(json.dumps(data, indent=2, sort_keys=True))
        return 0
    code = report(data)
    return code if args.strict else 0


if __name__ == "__main__":
    raise SystemExit(main())
