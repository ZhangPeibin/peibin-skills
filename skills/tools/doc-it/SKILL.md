---
name: doc-it
description: Use when the user wants to save an existing conversation, decisions or troubleshooting notes as local Markdown, or update a README from the discussion. Triggers include 把上面的讨论写成 MD、沉淀刚才的方案、把结论补进文档.
---

# Doc It

Keep decisions in the current session. Give the writer only the facts needed to edit the document.

## Choose the writer

| Situation | Action |
| --- | --- |
| A short edit fits in a few lines | Edit directly. |
| Substantial drafting, delegation and model choice authorized, fresh context available, and a known cheaper writer selectable | Dispatch one writer with the brief below. On Codex check available models and use `fork_turns: "none"` with an explicit allowed model and supported effort. |
| Same-model rule, unknown cost, missing capability or failed dispatch | State the limitation and edit directly. Check for partial edits first. Respect explicit cost limits. |

A skill cannot grant permission or switch the running model. Never forward the transcript, guess pricing or spawn another writer from the delegated task.

## Brief and edit

Read applicable instructions, the docs index and relevant README where present. Prefer the existing canonical page. Honor an explicit destination. For chat-only requests return Markdown without touching files. Use `to-feature-doc` for source-led analysis, `handoff` for session transfer and `to-spec` for formal specs.

Use this compact brief for either writer. Send it once, with secrets and private examples removed.

> Update docs/cache.md for operators in Chinese. Decision: invalidate on publish to avoid stale reads. Proposed TTL remains open. Rollout unverified. Preserve unrelated edits. Check docs/README.md and repair missing index links. Verify relative links and run git diff --check. Return only paths, decision line numbers, check results and unresolved questions.

Adapt the brief to the task. Include rejected options only when relevant. Write in the project's style, distinguishing decisions, observed behavior and open questions. If records conflict, flag the discrepancy. Never invent evidence or publish externally.

## Verify and report

Inspect the changed paths and relevant lines against the brief, including new files that Git diff skips. Fix omissions. Report the document link, actual writer and checks concisely.

| Common mistake | Correction |
| --- | --- |
| “Return the diff for review” duplicates the draft | Ask for line references and check results. |
| “The index already exists” | Verify the entry resolves to the edited page. |
