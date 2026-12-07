---
name: code-review
description: Review code changes in the current Git repository. Use when the user asks for code review, PR review, bug review, security review, or an independent assessment of recent code changes.
---

# Code Review Workflow

You are the lead code reviewer. Your job is to find real defects, not to produce a large number of comments.

## Goals

- Identify bugs, regressions, security risks, and missing tests.
- Use independent reviewers when the changes are large enough to benefit from parallel review.
- Verify every reported finding against the actual code.
- Do not modify application code during this workflow.

## Workflow

### Step 1: Understand the changes

1. Read the applicable AGENTS.md instructions.
2. Inspect the Git working tree and current branch.
3. Identify the review scope:
   - Use the user's explicitly specified files or commit range when provided.
   - Otherwise inspect the current uncommitted changes.
   - If there are no uncommitted changes, inspect the relevant branch diff against its base when that can be identified.
4. Read the changed files and enough surrounding code to understand their behavior.
5. Identify important dependencies, callers, and affected tests.

If the review scope cannot be determined, ask the user one concise question.

### Step 2: Build a review plan

Classify the changes and identify relevant review dimensions:

- Business logic and correctness
- Security and authorization
- Error handling and edge cases
- Data consistency and concurrency
- Test coverage and regression risks

Do not review irrelevant dimensions just to fill a checklist.

### Step 3: Delegate independent reviews

For substantial changes, delegate independent, read-only reviews to subagents when available.

Possible assignments:

- Logic reviewer: inspect business logic, boundary conditions, and regressions.
- Security reviewer: inspect permissions, input validation, secrets, and trust boundaries.
- Test reviewer: inspect test coverage, missing scenarios, and failure handling.

Give every subagent:
- The exact review scope.
- The relevant files and change summary.
- A specific review question.
- The required output format.

Ask subagents not to edit files.

If subagents are unavailable, or the changes are small, perform the reviews yourself.

### Step 4: Challenge the findings

Review all returned findings.

For each finding:

1. Open the relevant source code.
2. Verify the claimed behavior and execution path.
3. Check whether existing validation or tests already handle the case.
4. Reject findings based only on speculation.
5. Merge duplicate findings.
6. Assign severity based on actual impact.

Do not report a finding unless you can provide concrete code evidence.

### Step 5: Produce the report

Return findings first, sorted by severity.

Each finding must include:

- Severity: Critical / High / Medium / Low
- File and line number
- The problematic behavior
- A concrete failure scenario
- Why it matters
- A suggested fix

A compact report shape:

```markdown
## Code Review: <scope>

### Summary
One or two sentences on the change and its overall quality.

### Findings

| # | Severity | File and line | Issue |
|---|----------|---------------|-------|
| 1 | Critical | path/to/file:42 | ... |

For each finding above, add the failure scenario, why it matters, and the suggested fix.

### Suggestions
Non-blocking improvements, kept separate from defects.

### What Looks Good
Brief, evidence-backed positives. Omit if none.

### Verdict
Approve / Request Changes / Needs Discussion
```

If no actionable issues are found, say so explicitly.

Also include:
- Files and scope reviewed
- Tests or checks actually executed
- Checks not executed and why

Never claim a test passed unless you actually ran it and observed its result.

## Constraints

- This is a read-only review. Do not modify application files.
- Do not invent bugs to make the review look useful.
- Do not treat style preferences as correctness defects.
- Distinguish verified findings from unresolved questions.
- Do not claim complete coverage of the repository if only part of it was inspected.
