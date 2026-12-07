---
name: call-chain
description: Trace a feature's call chain from entry to effect, with `file:line` at every hop. Use when the user names a feature and asks for its call chain, trace, or end-to-end flow.
disable-model-invocation: true
---

# Call Chain

Trace a named feature from entry to effect: the ordered path of calls, every hop pinned to a `file:line`. Walk the code; every claim is a line you opened.

## 1. Anchor the entry

Name the first real hop: a CLI command, route, UI event, callback, or invoked function. If several entries exist, take the one the user named.

Done when you can state: `<trigger> reaches <file:line>`.

## 2. Walk the chain

Follow forward one hop at a time. Record the `file:line` that makes the next call, plus one plain sentence for what it does and hands on.

Label each boundary the path crosses: function → function, module → module, sync → async, thread → thread, process → process, in-process → network or UI. Ordering and failure change at a boundary.

End at the real side effect (a write, a request, a rendered event), not the first plausible function.

## 3. Branches

Where the chain splits, record the condition and the `file:line` that decides it. Walk the branch the user's scenario takes; list the rest in a clause. Every `if`, `except`, and guard on the path is either walked or marked off-path.

## 4. Present

Reply in the user's language, in plain language. Keep identifiers, paths, and `file:line` verbatim.

1. An indented call chain tree, one hop per line, each with `file:line`, a short label, and boundary tags.
2. A plain-language pass over the hops that need it.

## Failure modes

- **Stops at a dispatcher** — describing `send`, `dispatch`, or `handle` as if it did the work. Walk to the function that acts.
- **Invented lines** — a `file:line` you did not open.
- **Boundary blind** — no thread or async edges, so the reader cannot tell what runs where.

## Verify

- [ ] Every hop cites a line you actually opened.
- [ ] The chain reaches a real side effect, not a dispatcher.
- [ ] Every branch on the path is walked or marked off-path.
