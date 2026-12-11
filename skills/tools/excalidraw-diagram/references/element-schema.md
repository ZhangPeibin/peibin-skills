# Excalidraw element schema

Everything the builder writes, and everything Excalidraw needs back. Load the
file at [excalidraw.com](https://excalidraw.com) or in the VS Code extension to
confirm before delivery.

## Envelope

```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",
  "elements": [],
  "appState": { "gridSize": 20, "viewBackgroundColor": "#ffffff" },
  "files": {}
}
```

`files` stays empty unless the diagram embeds an image. `appState` is optional
but keeps the grid and background stable across machines.

## Shared element fields

Every element carries these; the builder fills them from one template.

| Field | Value |
| --- | --- |
| `id` | Unique string. Boxes use the caller's key; text and arrows get generated ids. |
| `type` | `rectangle`, `ellipse`, `diamond`, `text`, `arrow`, `line`, `frame` |
| `x`, `y` | Top-left corner in canvas units (1 unit ≈ 1 px at 100% zoom) |
| `width`, `height` | Bounding box; positive for all types |
| `angle` | `0` for upright |
| `strokeColor` | `"#1e1e1e"` |
| `backgroundColor` | `"transparent"`, or a palette hex |
| `fillStyle` | `"solid"` |
| `strokeWidth` | `2` |
| `strokeStyle` | `"solid"` (dashed means dependency) |
| `roughness` | `1` hand-drawn; `0` is the clean architectural look |
| `opacity` | `100` |
| `groupIds` | `[]`; add a shared id to move elements together |
| `frameId` | `null` |
| `roundness` | `{"type": 3}` for rounded rectangles, `null` otherwise |
| `seed`, `version`, `versionNonce` | Random per element; `versionNonce` changes on every edit |
| `isDeleted` | `false` |
| `boundElements` | `null`, or the text/arrow ids attached to this element |
| `updated` | Epoch milliseconds |
| `link`, `locked` | `null`, `false` |

## Rectangle, ellipse, diamond

Adds nothing beyond the shared fields. A rectangle with `backgroundColor` acts
as a container: place it behind its members by putting it earlier in
`elements`. Containment is not a field, only geometry.

## Text

```json
{
  "id": "req-label",
  "type": "text",
  "x": 56, "y": 132, "width": 121, "height": 20,
  "text": "Requirement",
  "originalText": "Requirement",
  "fontSize": 16,
  "fontFamily": 1,
  "textAlign": "center",
  "verticalAlign": "middle",
  "containerId": "req",
  "lineHeight": 1.25,
  "autoResize": true
}
```

- `containerId` names the shape or arrow the label belongs to, and that
  element's `boundElements` must list the text id back. Excalidraw re-centers a
  bound label on load, so the stored `x`/`y` only need to be close.
- Unbound text (`containerId: null`) is a title, annotation, or legend.
- `fontFamily`: `1` Virgil (hand-drawn), `2` Helvetica, `3` Cascadia (mono).
- `textAlign`: `center` in shapes, `left` for notes and titles.

## Arrow

```json
{
  "id": "req->plan",
  "type": "arrow",
  "x": 200, "y": 140, "width": 80, "height": 0,
  "points": [[0, 0], [80, 0]],
  "lastCommittedPoint": null,
  "startBinding": { "elementId": "req", "focus": 0, "gap": 4 },
  "endBinding": { "elementId": "plan", "focus": 0, "gap": 4 },
  "startArrowhead": null,
  "endArrowhead": "arrow"
}
```

- `points` are relative to `x`/`y`, starting at `[0, 0]`; a leftward arrow has
  a negative second point.
- `width`/`height` are absolute bounding-box sizes, so they stay positive.
- `binding.elementId` must name an existing element, or the arrow detaches on
  load and floats where it was drawn.
- Arrow labels are unbound text grouped with the arrow (`groupIds: [arrow-id]`),
  placed 8 px above the midpoint. Text bound to the arrow (`containerId` set to
  the arrow id) is re-centred on the line by Excalidraw and renders struck
  through, so keep the label separate and group it instead.
- `endArrowhead`: `"arrow"` for flow, `null` for a plain line.

## Text metrics

`text_width(text, font_size)` in the builder sums per-glyph advances: CJK and
full-width glyphs `1.0 em`, uppercase and `mwMW@%` `0.7 em`, space `0.3 em`,
the rest `0.55 em`. Height is `font_size * 1.25`.

Sizing a box from the label keeps text inside the shape:

```python
width = text_width(label, 16) + 2 * 16   # 16 px padding each side
height = text_height(16) + 2 * 12
```

The estimate is deliberately generous; Virgil and Helvetica both come in under
it, so a label that fits here renders without wrapping.

## Hand-written minimum

When the builder is unavailable, this is a complete valid file:

```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",
  "elements": [
    {
      "id": "a",
      "type": "rectangle",
      "x": 40, "y": 40, "width": 160, "height": 60, "angle": 0,
      "strokeColor": "#1e1e1e", "backgroundColor": "#a5d8ff",
      "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
      "roughness": 1, "opacity": 100, "groupIds": [], "frameId": null,
      "roundness": { "type": 3 }, "seed": 1, "version": 1,
      "versionNonce": 1, "isDeleted": false,
      "boundElements": [{ "type": "text", "id": "a-label" }],
      "updated": 1, "link": null, "locked": false
    },
    {
      "id": "a-label",
      "type": "text",
      "x": 60, "y": 60, "width": 120, "height": 20, "angle": 0,
      "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
      "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
      "roughness": 1, "opacity": 100, "groupIds": [], "frameId": null,
      "roundness": null, "seed": 2, "version": 1, "versionNonce": 2,
      "isDeleted": false, "boundElements": null, "updated": 1,
      "link": null, "locked": false,
      "text": "Start", "originalText": "Start", "fontSize": 16,
      "fontFamily": 1, "textAlign": "center", "verticalAlign": "middle",
      "containerId": "a", "lineHeight": 1.25, "autoResize": true
    }
  ],
  "appState": { "gridSize": 20, "viewBackgroundColor": "#ffffff" },
  "files": {}
}
```
