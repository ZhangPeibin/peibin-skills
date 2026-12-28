---
name: teach
description: "Explain how a subsystem works, where code belongs, or why a design was chosen. Use for walkthroughs, onboarding, design rationale and tradeoffs."
disable-model-invocation: true
---

# Teach

Explain the work in the user's language. Start with the smallest useful answer and match the depth to what the user is trying to do. If the scope is ambiguous, state your interpretation and explore it.

## Choose the evidence

- **How it works or where code belongs.** Inspect the relevant code. Trace a concrete example from entry to effect, identify the owning layer and point to the files or symbols that establish the behavior. For placement questions, compare nearby implementations.
- **Why it was built this way.** Find the introducing commit and later changes. Check available PR discussions, ADRs and issues for the authors' reasons and tradeoffs. Cite the record, label inferences and say what remains unknown. Current behavior alone cannot establish intent.
- **Both.** Connect the mechanism to the documented decision. Distinguish the original constraints from what still applies today.

Lead with the answer. Use a short example or a diagram when it makes the explanation easier to follow. Preserve uncertainty when simplifying. For a broad topic, explain one layer at a time and let the user steer the next step.

## Source

https://github.com/cursor/plugins/tree/ca782ed8b3c2c521cead8e1720d55c3a5dbf2347/pstack/skills/teach (MIT)

https://github.com/cursor/plugins/tree/ca782ed8b3c2c521cead8e1720d55c3a5dbf2347/pstack/skills/how (MIT)

https://github.com/cursor/plugins/tree/ca782ed8b3c2c521cead8e1720d55c3a5dbf2347/pstack/skills/why (MIT)
