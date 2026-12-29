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
npx skills add ZhangPeibin/peibin-skills --skill tdd --skill handoff -a opencode -y
npx skills add ZhangPeibin/peibin-skills --all -a codex -a opencode -y
```

Other options:

- **Claude Code**: load the repo as a plugin via [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json).
- **Clone**: `git clone git@github.com:ZhangPeibin/peibin-skills.git`, then symlink the skills you need into `~/.agents/skills` or `~/.cursor/skills`.

## Migrating to SEK

This pack provides standalone skills. See [SEK](https://github.com/ZhangPeibin/sek) for the full engineering workflow.

- Use `plan-it` in place of `requirements-analysis`, `to-spec` and `to-tickets`.
- Use `make-it` to execute an approved `plan-it` workspace in place of `implement`.
- Use SEK's `code-review` for reviews.

## Skills

[Archived skills and diagrams](./archive/README.md) are excluded from the plugin.

**Engineering practice** (`engineering/`)

- [to-commits](./skills/engineering/to-commits/) — Split uncommitted work into focused Conventional Commits.
- [to-pr](./skills/engineering/to-pr/) — Open a pull request from committed changes.
- [setup-engineering-workflow](./skills/engineering/setup-engineering-workflow/) — Configure workflows and AGENTS.md from the repo's real commands.
- [grilling](./skills/engineering/grilling/) — Stress-test a plan one question at a time.
- [in-your-own-words](./skills/engineering/in-your-own-words/) — Restate your goal and the problem you want to solve.
- [tdd](./skills/engineering/tdd/) — Build changes test-first with red-green-refactor.
- [gh-fix-ci](./skills/engineering/gh-fix-ci/) — Debug failing GitHub Actions checks.
- [handoff](./skills/engineering/handoff/) — Write a versioned handoff so another session can resume.

**Tools** (`tools/`)

- [to-feature-doc](./skills/tools/to-feature-doc/) — Write an engineering guide for an existing feature from its source.
- [call-chain](./skills/tools/call-chain/) — Trace a feature's call chain from entry to effect, with `file:line` at every hop.
- [diagram](./skills/tools/diagram/) — Draw terminal diagrams, Mermaid for Markdown, or editable Excalidraw workflows.
- [to-mermaid](./skills/tools/to-mermaid/) — Write Mermaid diagrams that render reliably in Markdown.
- [excalidraw-diagram](./skills/tools/excalidraw-diagram/) — Draw architecture, workflow, and state diagrams as editable Excalidraw files.

**Learning and explanation** (`learning/`)

- [teach](./skills/learning/teach/) — Explain a body of work plainly.

**Mobile** (`mobile/`)

- [init-flutter-app](./skills/mobile/init-flutter-app/) — Scaffold a Flutter app from `flutter-template`.
- [add-flutter-feature](./skills/mobile/add-flutter-feature/) — Add a layered feature to a `flutter-template` app.
- [android-app-monitor](./skills/mobile/android-app-monitor/) — Collect Android memory, CPU, frames, and logs through ADB.

## Provenance

Skills adapted from other projects keep their upstream license and a `SOURCE.json` with the pinned revision and URL. See the `Source` section in each skill's `SKILL.md`.

- [openai/skills](https://github.com/openai/skills) — `gh-fix-ci` (Apache-2.0).
- [mattpocock/skills](https://github.com/mattpocock/skills) — `tdd`, `grilling` (MIT).
- [cursor/plugins](https://github.com/cursor/plugins) — `in-your-own-words`, `teach` (includes guidance from `how` and `why`) (MIT).

## Development

```bash
make check   # repository contracts and skill tests
make benchmark  # Offline benchmark calibration (benchmarks/README.md)
make audit   # context-window cost and duplicated agent text
make lint    # Ruff on scripts
```

## License

[MIT](./LICENSE)
