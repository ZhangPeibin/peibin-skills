# Archived skills and diagrams

This directory mirrors the original paths. The plugin, skill checks and context audit cover the active catalog only. Archived entry points use `SKILL.md.archived` to prevent recursive discovery.

To restore a skill, move its directory back under `skills/<category>/`, rename the entry point to `SKILL.md`, register the directory in `.claude-plugin/plugin.json` and update both READMEs. Check dependencies and run `make check` and `make audit`.

- [Engineering](./skills/engineering/) includes the five [skills superseded by SEK](../README.md#migrating-to-sek) and the original `grill-with-docs`. Use `grilling` with documentation requested.
- [Learning](./skills/learning/) contains `how` and `why`. Both are covered by `teach`.
- [Tools](./skills/tools/) contains optional tools with their upstream licenses and source metadata.
- [Diagrams](./docs/diagrams/) shows the previous workflow.
