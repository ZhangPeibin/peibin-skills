# peibin-skills

A curated collection of reusable AI coding-agent skills and engineering workflows for Codex, Claude Code, and Cursor.

[English](./README.md) | [简体中文](./README.zh-CN.md)

## Install

```bash
git clone git@github.com:ZhangPeibin/peibin-skills.git
```

- **Claude Code**: load the repo as a plugin via [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json).
- **Codex / Cursor**: symlink the skills you need into `~/.agents/skills` or `~/.cursor/skills`.
- **One skill**: `npx skills add ./skills/personal/<skill> --agent codex --copy -y`.

## Workflow

Requirements → spec → tickets → implementation → commits → pull request.

```text
$requirements-analysis → $to-spec → $in-your-own-words → $to-tickets → $implement → $to-commits → $to-pr
```

[![Skill workflow](./docs/diagrams/skill-workflow.png)](./docs/diagrams/skill-workflow.excalidraw)

## Skills

**Workflow**

- [requirements-analysis](./skills/personal/requirements-analysis/) — Clarify a feature one decision at a time and preserve the discussion.
- [to-spec](./skills/personal/to-spec/) — Turn the current conversation into a spec and publish it to the issue tracker.
- [in-your-own-words](./skills/personal/in-your-own-words/) — Restate the goal and problem so you can confirm the spec.
- [to-tickets](./skills/personal/to-tickets/) — Break a spec into tracer-bullet tickets with blocking edges.
- [implement](./skills/personal/implement/) — Build a spec or ticket in its configured worktree.
- [to-commits](./skills/personal/to-commits/) — Split uncommitted work into focused Conventional Commits.
- [to-pr](./skills/personal/to-pr/) — Open a pull request from committed changes.

**Documents**

- [to-feature-doc](./skills/personal/to-feature-doc/) — Write an engineering guide for an existing feature from its source.
- [call-chain](./skills/personal/call-chain/) — Trace a feature's call chain from entry to effect, with `file:line` at every hop.
- [to-mermaid](./skills/personal/to-mermaid/) — Write Mermaid diagrams that render reliably in Markdown.

**Setup and review**

- [setup-engineering-workflow](./skills/personal/setup-engineering-workflow/) — Configure workflows and AGENTS.md from the repo's real commands.
- [domain-modeling](./skills/personal/domain-modeling/) — Build and sharpen the project's domain model.
- [grill-with-docs](./skills/personal/grill-with-docs/) — Interview a design and write its ADRs and glossary as you go.
- [code-review](./skills/personal/code-review/) — Review a scoped change for evidence-backed regressions.
- [handoff](./skills/personal/handoff/) — Write a versioned handoff so another session can resume.

**Mobile**

- [init-flutter-app](./skills/personal/mobile/init-flutter-app/) — Scaffold a Flutter app from `flutter-template`.
- [add-flutter-feature](./skills/personal/mobile/add-flutter-feature/) — Add a layered feature to a `flutter-template` app.
- [android-app-monitor](./skills/personal/mobile/android-app-monitor/) — Collect Android memory, CPU, frames, and logs through ADB.

## Vendored skills

- [mattpocock/skills](./skills/vendor/mattpocock/) — `tdd`, `writing-great-skills`, `grilling`.
- [pstack skills](./skills/vendor/poteto/) — `how`, `why`, `teach`, `unslop`.
- [Anthropic skills](./skills/vendor/anthropic/) — `skill-creator`, `pdf`, `docx`, `frontend-design`, `webapp-testing`.
- [OpenAI skills](./skills/vendor/openai/) — `openai-docs`, `gh-fix-ci`, `security-best-practices`.

Each collection records its upstream revision in a local `SOURCE.json` and keeps the upstream license.

## Development

```bash
make check   # repository contracts and skill tests
make audit   # context-window cost and duplicated agent text
make lint    # Ruff on scripts
```

## License

[MIT](./LICENSE)
