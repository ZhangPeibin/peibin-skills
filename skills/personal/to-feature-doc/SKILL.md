---
name: to-feature-doc
description: Write a grounded engineering document for an existing feature by reading its source, covering purpose, architecture, data flow, invariants, and behaviour for a new engineer.
disable-model-invocation: true
argument-hint: "<feature/module name or path>"
---

# To-Feature-Doc

Write one Markdown document that orients a new engineer around an existing feature: what it does, how it is structured, how data flows, and where to read. Describe the code as it is today.

## Rules

- **Read before you write.** Trace the actual source. Never fill gaps with how similar systems usually work.
- **Cite real paths.** Use repo-relative paths, and `path/file.ts:function` for entry points.
- **Mark inference.** Anything not confirmed by code, tests, comments, git history, or ADRs gets `(inferred)`.
- **Describe, don't editorialize.** Put problems and sharp edges in one Gotchas section.
- **Use `to-mermaid` for every diagram.** A diagram without prose explaining what to learn from it is incomplete.

## Inputs

Resolve and state:

- **Scope**: the feature, its entry points and directories, and what is out of scope.
- **Output**: default `docs/<feature>.md`, or the repo's existing docs convention.
- **Audience**: a new engineer who will navigate the code.

Ask one focused question only when a different answer would materially change the document.

## Workflow

1. **Map the scope**: entry points, boundaries, out-of-scope neighbours.
2. **Read the system** across: purpose and domain terms; structure and ownership; state and lifecycle; main flows, errors, and side effects; public surface, data, and config; tests and local run steps; history that explains non-obvious decisions.
3. **Inventory invariants** when the feature has shares, pricing, settlement, ledger, balances, concurrency, or ordering rules. Each invariant needs a row in Mental model → Invariants and an expansion in the matching Core behaviour subsection.
4. **Write** using [TEMPLATE.md](TEMPLATE.md). Fill sections from evidence; drop a heading only when the concept genuinely does not exist.
5. **Verify** against the checklist below.

## Diagrams

- `flowchart`: components, layers, dependency direction.
- `sequenceDiagram`: API/service call order, async pipelines.
- `stateDiagram`: lifecycle and state transitions.
- One view per diagram; split rather than overload.
- For settlement, pricing, ledger, or balance flows, follow the flow with a Consistency statement: formula, included and excluded balances, the invariant it preserves, and any clamps.

## Verify

Grounding:

- [ ] Every referenced path and entry point exists.
- [ ] Described flows match the code.
- [ ] Inferred claims are marked `(inferred)`.

Completeness, a newcomer can answer yes to each applicable item:

- [ ] Why the feature exists and what it does not own.
- [ ] The mental model and domain terms.
- [ ] Main components and their dependencies.
- [ ] Primary and secondary flows, including failures and side effects.
- [ ] Applicable invariants, where they are enforced, and consistency statements.
- [ ] How to invoke it, what data and config it needs, where to start reading, and how to test locally.
- [ ] Non-obvious traps and related reading.

Merge any section that only restates a path list or a diagram. A document a newcomer cannot trust is worse than no document.
