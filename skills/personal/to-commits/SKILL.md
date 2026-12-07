---
name: to-commits
description: Turn uncommitted changes into small, logically grouped Conventional Commits with a safe git workflow.
disable-model-invocation: true
---

# To-Commits

Turn the current uncommitted changes into one or more small Conventional Commits. Each commit is one logical change; do not split one change just to make more commits.

## Inspect and protect

- Run `git status --porcelain=v1`, `git diff --cached`, and `git diff`. Read untracked text files before grouping. Report untracked binary, large, or suspected-secret files and ask before including them.
- Existing staged content is user-owned: never unstage, reset, or restage it.
- If the index already holds more than one planned group, or a file has both staged and unstaged changes that must be separated, stop and ask. Commit a pre-staged group only when it exactly matches one planned group.

## Group and confirm

- One logical change per commit; split unrelated areas. Sort dependencies: core/shared, business logic, API, tests, chore/docs.
- Never split one logical change across commits. When a change makes one file start calling another, commit both files together. Keep tests with the change they cover or in one dedicated test commit.
- Keep docs and chores in their own commit; do not attach README or docs to a code commit.
- Use the same scope for files in the same package, and choose a scope that matches the module path or concern.
- Use Conventional Commits: `<type>[scope]: <description>`, imperative, about 72 characters. Add a body or `BREAKING CHANGE:` only when needed.
- Show the plan: groups, files, staged state, messages, skipped secrets and binaries. Ask "Proceed?" and wait for explicit confirmation.

## Execute

- After confirmation, stage only the planned files for each group with `git add -- <files>` and commit. Use a HEREDOC for multi-line messages.
- Do not modify working-tree files. Index changes for `git add` and `git commit` are allowed.

## Boundaries

- Never force-push, `reset --hard`, rebase, or amend unless the user explicitly asks.
- Push, merge, or open a PR only with separate confirmation naming the branch. Never push to a protected branch without a warning and confirmation; prefer a PR.
- Do not commit suspected secrets. Stop on an empty diff.
- If the repository already runs commitlint or a secret scan, rely on it; do not add tooling unasked.
