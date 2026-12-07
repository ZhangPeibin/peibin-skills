# peibin-skills

A curated collection of reusable AI coding-agent skills and engineering workflows for Codex, Claude Code, and Cursor.

[English](./README.md) | [简体中文](./README.zh-CN.md)

## Install

Install the whole pack with the skills CLI:

```bash
npx skills add ZhangPeibin/peibin-skills
```

Pick specific skills or agents:

```bash
npx skills add ZhangPeibin/peibin-skills --list
npx skills add ZhangPeibin/peibin-skills --skill code-review --skill handoff -a opencode -y
npx skills add ZhangPeibin/peibin-skills --all -a codex -a opencode -y
```

Other options:

- **Claude Code**: load the repo as a plugin via [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json).
- **Clone**: `git clone git@github.com:ZhangPeibin/peibin-skills.git`, then symlink the skills you need into `~/.agents/skills` or `~/.cursor/skills`.

## Workflow

Pick the smallest flow that fits the change.

**Small change** (1-3 files, under a day)

```text
$tdd → $code-review → $to-commits → $to-pr
```

Skip spec and tickets.

**Normal feature** (multiple files, needs splitting)

```text
$to-spec → $in-your-own-words → $to-tickets → $implement → $code-review → $to-commits → $to-pr
```

**Ambiguous or cross-module requirement**

```text
$requirements-analysis → $grilling → $to-spec → $to-tickets → $implement → $code-review → $to-commits → $to-pr
```

Use `$grill-with-docs` instead of `$grilling` when the design needs ADRs and a glossary. Use `$handoff` when the work spans sessions.

## Skills

**Engineering practice** (`engineering/`)

- [requirements-analysis](./skills/engineering/requirements-analysis/) — Clarify a feature one decision at a time and preserve the discussion.
- [to-spec](./skills/engineering/to-spec/) — Turn the current conversation into a spec and publish it to the issue tracker.
- [in-your-own-words](./skills/engineering/in-your-own-words/) — Restate the goal and problem so you can confirm the spec.
- [to-tickets](./skills/engineering/to-tickets/) — Break a spec into tracer-bullet tickets with blocking edges.
- [implement](./skills/engineering/implement/) — Build a spec or ticket in its configured worktree.
- [to-commits](./skills/engineering/to-commits/) — Split uncommitted work into focused Conventional Commits.
- [to-pr](./skills/engineering/to-pr/) — Open a pull request from committed changes.
- [setup-engineering-workflow](./skills/engineering/setup-engineering-workflow/) — Configure workflows and AGENTS.md from the repo's real commands.
- [grill-with-docs](./skills/engineering/grill-with-docs/) — Interview a design and write its ADRs and glossary as you go.
- [grilling](./skills/engineering/grilling/) — Stress-test a plan one question at a time.
- [tdd](./skills/engineering/tdd/) — Build changes test-first with red-green-refactor.
- [code-review](./skills/engineering/code-review/) — Review a scoped change and report only verified, evidence-backed defects.
- [gh-fix-ci](./skills/engineering/gh-fix-ci/) — Debug failing GitHub Actions checks.
- [security-best-practices](./skills/engineering/security-best-practices/) — Language and framework security review.
- [handoff](./skills/engineering/handoff/) — Write a versioned handoff so another session can resume.

**Tools** (`tools/`)

- [to-feature-doc](./skills/tools/to-feature-doc/) — Write an engineering guide for an existing feature from its source.
- [call-chain](./skills/tools/call-chain/) — Trace a feature's call chain from entry to effect, with `file:line` at every hop.
- [to-mermaid](./skills/tools/to-mermaid/) — Write Mermaid diagrams that render reliably in Markdown.
- [docx](./skills/tools/docx/) — Create, read, and edit Word documents.
- [pdf](./skills/tools/pdf/) — Read, edit, merge, split, and fill PDFs.
- [webapp-testing](./skills/tools/webapp-testing/) — Drive and test local web apps with Playwright.
- [frontend-design](./skills/tools/frontend-design/) — Give UI a distinctive visual direction.
- [skill-creator](./skills/tools/skill-creator/) — Create, edit, benchmark, and optimize skills.
- [writing-great-skills](./skills/tools/writing-great-skills/) — Principles for writing predictable skills.
- [unslop](./skills/tools/unslop/) — Remove AI tells and hype from writing.

**Learning and explanation** (`learning/`)

- [how](./skills/learning/how/) — Explain how a subsystem works and where code belongs.
- [why](./skills/learning/why/) — Trace design rationale and tradeoffs from the record.
- [teach](./skills/learning/teach/) — Explain a body of work plainly.

**Mobile** (`mobile/`)

- [init-flutter-app](./skills/mobile/init-flutter-app/) — Scaffold a Flutter app from `flutter-template`.
- [add-flutter-feature](./skills/mobile/add-flutter-feature/) — Add a layered feature to a `flutter-template` app.
- [android-app-monitor](./skills/mobile/android-app-monitor/) — Collect Android memory, CPU, frames, and logs through ADB.

## Provenance

Skills adapted from other projects keep their upstream license and a `SOURCE.json` with the pinned revision and URL. See the `Source` section in each skill's `SKILL.md`.

- [anthropics/skills](https://github.com/anthropics/skills) — `docx`, `pdf`, `skill-creator`, `webapp-testing`, `frontend-design` (Apache-2.0).
- [openai/skills](https://github.com/openai/skills) — `gh-fix-ci`, `security-best-practices` (Apache-2.0).
- [mattpocock/skills](https://github.com/mattpocock/skills) — `tdd`, `grilling`, `writing-great-skills` (MIT).
- [cursor/plugins](https://github.com/cursor/plugins) — `how`, `why`, `teach`, `unslop` (MIT).

## Development

```bash
make check   # repository contracts and skill tests
make audit   # context-window cost and duplicated agent text
make lint    # Ruff on scripts
```

## License

[MIT](./LICENSE)
