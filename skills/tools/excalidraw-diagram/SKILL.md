---
name: excalidraw-diagram
description: Draw engineering diagrams and deliver them as editable .excalidraw files. Use for architecture, workflow, sequence, state-machine, dependency, or data-flow diagrams, and for diagrams destined for a README.
---

# Excalidraw Diagram

Deliver an editable `.excalidraw` file that carries **one idea**.

## 1. Name the idea

Write one sentence before drawing: *the reader should see that ___.*

A sentence that needs "and" is two ideas, so it is two diagrams in two files.

Done when the sentence fits one line and names a system boundary.

## 2. Pick the type

Match the shape of the relationship:

| Relationship | Type |
| --- | --- |
| Components and boundaries | Architecture |
| Stages in order | Workflow |
| Messages over time | Sequence |
| Conditions between states | State machine |
| Parallel prerequisites | Dependency |
| Data changing hands | Data flow |

Done when you can name the table row.

## 3. Lay it out

- Sequential flow runs left to right; layers run top to bottom.
- A container marks ownership. Draw one only where a boundary is real.
- Snap to a 20 px grid and leave one cell between unrelated nodes.
- Node labels are short nouns. Explanation goes in a note element beside the node.

Done when the **reading path** holds: the eye enters top-left, travels one
direction, exits bottom-right, and never backtracks or crosses a line.

## 4. Emit the file

Use the bundled builder so ids, seeds, and arrow anchors come out right:

1. Copy [scripts/excalidraw.py](scripts/excalidraw.py) into the OS temp
   directory.
2. Write a build script beside it and `import excalidraw`.
3. Run it to write the `.excalidraw` file.

```python
from excalidraw import Diagram

d = Diagram()
req = d.box("req", "Requirement", 40, 100)
plan = d.box("plan", "Planning", 280, 100, color="green")
d.link(req, plan, label="approved")
d.title("Feature flow", 40, 20)
d.note("Dashed borders mark open questions", 40, 220)
d.save("diagram.excalidraw")
```

`box()` returns the element id; `link()` draws the arrow between two boxes and
takes an optional label; `note()` and `title()` add free text with no container.

Hand-writing the JSON envelope is the fallback; field lists, ids, and font
metrics are in [references/element-schema.md](references/element-schema.md).

Done when the file exists and step 5 exits 0.

## 5. Check the file

Mechanical checks first:

```bash
python3 excalidraw.py check diagram.excalidraw
```

It reports duplicate or missing ids, broken bindings, overlapping boxes, and
labels wider than their shape.

Then read the picture yourself:

| Check | Fail looks like |
| --- | --- |
| Every node from the idea sentence is present | A component in the source is missing |
| Containers match the source's boundaries | Two systems share a box |
| Every arrow carries a label | The reader must guess a connection |
| The reading path holds | The eye doubles back or jumps across the canvas |

Done when the script exits 0 and all four rows pass. Report "validated" only
after both halves ran.

## 6. Report

Name the idea, list the files written, state every assumption about the
source, and give the check result from step 5.

## Failure modes

- **Picture, not elements** — a rendered image or a single merged group where
  the user needs to drag a box and edit its text. Keep one element per node,
  label, and arrow.
- **Everything diagram** — one canvas holding architecture, workflow, and
  state transitions. The reader cannot find the idea; split it.
- **Validated without looking** — the script passed and nobody opened the
  file, so a missing component or a crossed arrow ships.

## Style

| Color | Meaning |
| --- | --- |
| Blue | Main components |
| Purple | Agents and model calls |
| Green | Outcomes, completed stages |
| Orange | Human decisions, external dependencies |
| Red | Failure, blocked states |
| Gray | Supporting detail |

Defaults: 20 px title, 16 px node label, 12 px annotation.

Deliver `.excalidraw` alone, or add a `.mmd` beside it when the diagram also
ships in Markdown. Mermaid syntax belongs to the `to-mermaid` skill.
