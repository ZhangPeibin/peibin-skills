# Mission: a reliable AI agent skill library

Build a curated set of predictable, reusable skills for software engineering. Personal skills are maintained here; vendored skills keep upstream provenance and are enabled only when they add workflow value.

These invariants are executable in `make check`:

- plugin paths exist and every personal skill is registered
- every registered skill has a name matching its directory, a non-empty description of at most 1024 characters, and `agents/openai.yaml` metadata
- personal skills with scripts have tests
- vendored collections record an upstream revision and license
- skill names are unique across the tree
- paths referenced by `AGENTS.md` exist

`make audit` reports context-window cost and duplicated text. `make lint` runs Ruff on the scripts.

One principle stays human judgment: prefer a small active skill set over enabling every collected skill.
