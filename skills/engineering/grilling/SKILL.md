---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or asks to document decisions and terminology during a design interview.
---

Interview me relentlessly about every aspect of this until we reach a shared understanding. Walk down each branch of the decision tree, resolving dependencies between decisions one-by-one. For each question, provide your recommended answer.

Ask the questions one at a time, waiting for feedback on each question before continuing. Asking multiple questions at once is bewildering.

If a *fact* can be found by exploring the environment (filesystem, tools, etc.), look it up rather than asking me. The *decisions*, though, are mine — put each one to me and wait for my answer.

Do not implement the plan until I confirm we have reached a shared understanding.

## Optional documentation

When the user asks for documentation, record agreed architectural decisions as concise ADRs and agreed terms in the project glossary as the interview progresses. Follow existing repository conventions. If none exist, use `docs/adr/` and `CONTEXT.md` in the relevant project. Capture the decision, rationale and tradeoffs. Update existing entries when appropriate and keep open questions separate from agreed decisions. Otherwise keep the interview conversational.

## Source

https://github.com/mattpocock/skills/tree/2ab958093e83e0ec752e6c1c5932da465bf23e0c/productivity/grilling (MIT)
