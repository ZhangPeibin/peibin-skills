# <Feature name>

<One sentence: what this is and who uses it.>

## Purpose

- The user or system outcome.
- In scope and out of scope: what this owns versus what it delegates.
- Background needed to read the rest.

## Mental model

The core abstraction and main moving parts in plain language.

### Invariants

| Type | Invariant | What it guarantees | Details |
| ---- | --------- | ------------------ | ------- |
| Concurrency | e.g. idempotency key, row locks | | §<flow> |
| Accounting | e.g. unit-price continuity, conservation | | §<flow> → Consistency statement |
| Temporal / ordering | e.g. settlement step order, T+1 boundary | | §<flow> |

Only applicable types. Each row is expanded in Core behaviour. Accounting and Concurrency are required for settlement or ledger modules unless explicitly N/A.

## Domain concepts

| Term / entity | Meaning in this feature | Primary code or storage |
| ------------- | ----------------------- | ----------------------- |
| `<term>` | <definition grounded in code> | `path/to/types.ts` or table `foo` |

Omit only if the feature has no vocabulary beyond generic CRUD.

## Architecture

Who owns what and what must not import what. Add a `flowchart` when there are multiple moving parts.

```mermaid
flowchart TD
  Entry["entry/handler"] --> Core["domain logic"]
  Core --> Store[("persistence")]
  Core --> External["external service"]
```

## Core behaviour

Cover:

1. **Primary flow**: the path a newcomer debugs first.
2. **Secondary flows**: jobs, webhooks, admin paths, migrations.
3. **State and lifecycle**: what changes, when, and any idempotency or concurrency rules.
4. **Errors and edge cases**: validation failures, retries, partial failure, silent defaults.

For each major flow, prose plus a `sequenceDiagram` when ordering matters.

```mermaid
sequenceDiagram
  Caller->>Handler: "POST /api/..."
  Handler->>Service: "Subscribe(...)"
  Service->>Ledger: "Post debit"
  Service->>Repo: "Create order + position"
  Service-->>Caller: "pending order"
```

### Consistency statement

For settlement, pricing, ledger, or balance flows:

- **Formula**: numerator, denominator, included and excluded balances.
- **Invariant preserved**: which row in Mental model → Invariants this maintains, and how it links to adjacent steps.
- **Clamps, zero floors, inferred shortcuts.**

## Interfaces

### Entry points

Handlers, CLI, consumers, SDK methods; auth; sync versus async.

### Data

Key types, tables, message shapes; which layer validates.

### Configuration

Env vars, flags, defaults, and what breaks when misconfigured.

## Dependencies

| Dependency | Role | Call site |
| ---------- | ---- | --------- |
| `<module or service>` | <why it is needed> | `path/to/call/site` |

Internal neighbours and external systems, one row each.

## Key files

| File | What to look here for |
| ---- | --------------------- |
| `path/to/entry.ts` | <entry point> |
| `path/to/core.ts` | <core logic> |

Order by onboarding value: entry, core, persistence, tests.

## Testing and local development

Test files, fixtures, `make` targets, and smoke steps in the repo. If tests are thin or missing, say so.

## Design decisions and gotchas

- **Decision**: the choice and its reason, citing an ADR or commit, or marked `(inferred)`.
- **Gotcha**: a trap, non-obvious constraint, or known rough edge.

## Related reading

ADRs, parent design docs, or adjacent modules to open next. Omit if none exist.
