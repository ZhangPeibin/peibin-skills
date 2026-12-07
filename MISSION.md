# Mission: a reliable AI agent skill library

Build a curated set of predictable, reusable skills for software engineering. Skills live under `skills/` and are registered in `.claude-plugin/plugin.json`. Skills adapted from other projects keep their upstream license and a `SOURCE.json` with the pinned revision and URL.

Invariants enforced by `make check`:

- every skill under `skills/` is registered in the plugin
- every registered skill has a name matching its directory, a non-empty description of at most 1024 characters, and `agents/openai.yaml` metadata
- skills with scripts have tests
- skills that record a source have a revision and a license file beside them
- skill names are unique across the tree
- paths referenced by `AGENTS.md` exist

`make audit` reports context-window cost and duplicated text. `make lint` runs Ruff on the scripts.
