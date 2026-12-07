# peibin-skills

A curated collection of reusable AI coding-agent skills and engineering workflows for Codex, Claude Code, and Cursor.

[English](./README.md) | [简体中文](./README.zh-CN.md)

## Install

```bash
git clone git@github.com:ZhangPeibin/peibin-skills.git
```

- **Claude Code**: load the repo as a plugin via [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json).
- **Codex / Cursor**: symlink the skills you need into `~/.agents/skills` or `~/.cursor/skills`.
- **One skill**: `npx skills add ./skills/<skill> --agent codex --copy -y`.

## Workflow

Requirements → spec → tickets → implementation → commits → pull request.

```text
$requirements-analysis → $to-spec → $in-your-own-words → $to-tickets → $implement → $to-commits → $to-pr
```

[![Skill workflow](./docs/diagrams/skill-workflow.png)](./docs/diagrams/skill-workflow.excalidraw)

## Skills

**Planning and delivery**

- [requirements-analysis](./skills/requirements-analysis/) — Clarify a feature one decision at a time and preserve the discussion.
- [to-spec](./skills/to-spec/) — Turn the current conversation into a spec and publish it to the issue tracker.
- [in-your-own-words](./skills/in-your-own-words/) — Restate the goal and problem so you can confirm the spec.
- [to-tickets](./skills/to-tickets/) — Break a spec into tracer-bullet tickets with blocking edges.
- [implement](./skills/implement/) — Build a spec or ticket in its configured worktree.
- [to-commits](./skills/to-commits/) — Split uncommitted work into focused Conventional Commits.
- [to-pr](./skills/to-pr/) — Open a pull request from committed changes.

**Review and continuity**

- [code-review](./skills/code-review/) — Review a scoped change for evidence-backed regressions.
- [handoff](./skills/handoff/) — Write a versioned handoff so another session can resume.

**Understanding code**

- [to-feature-doc](./skills/to-feature-doc/) — Write an engineering guide for an existing feature from its source.
- [call-chain](./skills/call-chain/) — Trace a feature's call chain from entry to effect, with `file:line` at every hop.
- [to-mermaid](./skills/to-mermaid/) — Write Mermaid diagrams that render reliably in Markdown.

**Design and process**

- [setup-engineering-workflow](./skills/setup-engineering-workflow/) — Configure workflows and AGENTS.md from the repo's real commands.
- [domain-modeling](./skills/domain-modeling/) — Build and sharpen the project's domain model.
- [grill-with-docs](./skills/grill-with-docs/) — Interview a design and write its ADRs and glossary as you go.
- [grilling](./skills/grilling/) — Stress-test a plan one question at a time.
- [tdd](./skills/tdd/) — Build changes test-first with red-green-refactor.
- [writing-great-skills](./skills/writing-great-skills/) — Principles for writing predictable skills.

**Explanation and writing**

- [how](./skills/how/) — Explain how a subsystem works and where code belongs.
- [why](./skills/why/) — Trace design rationale and tradeoffs from the record.
- [teach](./skills/teach/) — Explain a body of work plainly.
- [unslop](./skills/unslop/) — Remove AI tells and hype from writing.

**Documents and web**

- [docx](./skills/docx/) — Create, read, and edit Word documents.
- [pdf](./skills/pdf/) — Read, edit, merge, split, and fill PDFs.
- [skill-creator](./skills/skill-creator/) — Create, edit, benchmark, and optimize skills.
- [webapp-testing](./skills/webapp-testing/) — Drive and test local web apps with Playwright.
- [frontend-design](./skills/frontend-design/) — Give UI a distinctive visual direction.
- [openai-docs](./skills/openai-docs/) — Answer OpenAI and Codex questions from official docs.
- [gh-fix-ci](./skills/gh-fix-ci/) — Debug failing GitHub Actions checks.
- [security-best-practices](./skills/security-best-practices/) — Language and framework security review.

**Mobile**

- [init-flutter-app](./skills/mobile/init-flutter-app/) — Scaffold a Flutter app from `flutter-template`.
- [add-flutter-feature](./skills/mobile/add-flutter-feature/) — Add a layered feature to a `flutter-template` app.
- [android-app-monitor](./skills/mobile/android-app-monitor/) — Collect Android memory, CPU, frames, and logs through ADB.

## Provenance

Skills adapted from other projects keep their upstream license and a `SOURCE.json` with the pinned revision and URL. See the `Source` section in each skill's `SKILL.md`.

- [anthropics/skills](https://github.com/anthropics/skills) — `docx`, `pdf`, `skill-creator`, `webapp-testing`, `frontend-design` (Apache-2.0).
- [openai/skills](https://github.com/openai/skills) — `openai-docs`, `gh-fix-ci`, `security-best-practices` (Apache-2.0).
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
