# Skill microbenchmarks

Run `make benchmark` from the Git checkout for a free offline preflight. It
loads the prompts against HEAD and replays ten existing handoff artifacts
through the fact checks. Historical artifacts include both compact and full
profiles. This verifies the scoring rules against examples, without measuring
model performance. Run `make check` for scorer and fake transport tests.

## Live comparison

For `code-review`, the runner checks the Git ref and working tree independently.
Each uses the active skill when present and otherwise reads
`archive/skills/engineering/code-review/SKILL.md.archived`. This keeps older
refs usable and measures the repository copy, not the installed SEK skill.

Set OPENAI_API_KEY in the environment and MODEL to a Chat Completions model
supporting developer messages. Start with three paid requests.

```sh
python3 benchmarks/run.py --model "$MODEL" --skill code-review --case absolute \
  --repeat 1 --out benchmarks/smoke.jsonl
```

A full run makes 297 paid requests. Cost depends on model pricing and actual
tokens. The runner sends synthetic prompts and selected Skill text, including
local edits, to the OpenAI API. Check local changes before running.

```sh
python3 benchmarks/run.py --model "$MODEL" --ref main --out benchmarks/results.jsonl
```

Each case runs three times per arm in rotating order. Baseline gets the task
alone with common formatting instructions. The main arm loads Skill text from
the resolved Git ref. Candidate loads the working tree. Both include the TDD
references for TDD tasks. Identical input hashes mean identical prompts, so
differences between those arms measure sampling noise. Pin a model snapshot
and retain the benchmark revision for repeat comparisons.

The summary shows passes, mean total tokens and mean wall seconds. JSONL
includes raw answers, model, reference commit, prompt hash and per-case checks.
Compare matching skill, case and repeat across arms. Inspect disagreements
before attributing gains to a Skill. API errors stop the run and leave completed
rows intact. Use a new output path for another run.

## What a pass means

* **code-review** requires a valid failing input on seven buggy functions or
  a null witness on three correct functions. Any true counterexample counts.
  The explanation is ungraded. Invalid JSON fails.
* **tdd** replays a proposed sequence of tests and patches. Each patch needs
  a preceding red test and must turn all accumulated tests green. The final
  implementation must pass all eleven inputs. Only predefined patches can
  run. This measures a proposed sequence in a simulator. It cannot verify
  actual editor actions, realistic test quality or refactoring.
* **handoff** checks English fact patterns and rejects known synthetic
  sensitive strings. Keyword matches can overlook contradictions and reject
  paraphrases. This score does not validate the Markdown schema or prove
  that a successor can resume.

These are single-turn, explicitly supplied instructions. Automatic routing,
tool use and end-to-end repository tasks require separate evaluations.

## Codex CLI

With an existing Codex login, try one case across all three arms. This uses
your Codex quota and does not require OPENAI_API_KEY in the benchmark process.

```sh
python3 benchmarks/run.py --runner codex --model default --skill code-review \
  --case absolute --repeat 1 --out benchmarks/cli.jsonl
```

The adapter targets Codex CLI 0.180.0. It starts a fresh ephemeral read-only
turn in an empty temporary directory with user configuration, memory reads,
host skill discovery, shell, plugins, apps, web search and subagents disabled.
It uses the default provider. Custom providers in user config are ignored.
Skill instructions are prepended to the task via stdin. This tests explicit
prompting, without installing the candidate. Keep CLI and API scores separate
because message roles, built-in context and token accounting differ.

Each row records the requested CLI model and input plus output tokens. Cached
input is already included. Time includes CLI startup. The runner stops on a
failed process, 180-second timeout, unexpected tool activity or incomplete turn.
Only completed measurements are saved. An empty JSONL means no measurements.

With `--model default` the CLI selects the account default. The recorded
model label is then literally `default`. For repeatable comparisons, replace
it with a supported explicit model identifier.

## Multi-input reviews and concurrency

Three additional code-review cases cover cursor pagination (`paginate`),
per-store order deduplication (`billing`) and interval union (`merge`).
Each includes six calls. The model must identify exactly the calls with
incorrect return values. Independent Python references compute the answer
key. Order is irrelevant. Duplicate or out-of-range IDs fail. Inspect
`missed` and `spurious` in JSONL to distinguish omissions from false alarms.
The explanation remains ungraded.

```sh
python3 benchmarks/run.py --runner codex --model default --case paginate \
  --jobs 3 --repeat 1 --out benchmarks/pagination-smoke.jsonl
```

By default requests run serially. Use `--jobs 2` or `--jobs 3` to overlap
arms within a single case and repetition. This does not reduce quota use.
Results are written in completion order. If a request fails, the runner
saves successful peers in the current batch and stops before the next batch.
Use serial mode for latency comparisons to avoid resource contention.
