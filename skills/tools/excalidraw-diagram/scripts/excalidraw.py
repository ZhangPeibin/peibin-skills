#!/usr/bin/env python3
"""Build and check editable Excalidraw diagram files.

The builder keeps one element per node, label, and arrow, so the result opens
in Excalidraw as something a reader can drag and retype.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
import time
import uuid
from pathlib import Path
from typing import Any, Sequence

APP_STATE = {
    "gridSize": 20,
    "viewBackgroundColor": "#ffffff",
    "scrollX": 0,
    "scrollY": 0,
    "zoom": {"value": 1},
}

COLORS = {
    "blue": "#a5d8ff",
    "purple": "#d0bfff",
    "green": "#b2f2bb",
    "orange": "#ffd8a8",
    "red": "#ffc9c9",
    "gray": "#e9ecef",
}

SHAPES = ("rectangle", "ellipse", "diamond")
ELEMENT_TYPES = set(SHAPES) | {"text", "arrow", "line"}

FONT_SIZE = 16
TITLE_SIZE = 20
NOTE_SIZE = 12
LINE_HEIGHT = 1.25

PAD_X = 16
PAD_Y = 12
MIN_WIDTH = 120
MIN_HEIGHT = 48
MIN_GAP = 8

Bounds = tuple[float, float, float, float]


def _glyph_em(character: str) -> float:
    """Rough advance width of one glyph, in em, for layout and fit checks."""
    if ord(character) >= 0x2E80:
        return 1.0
    if character == " ":
        return 0.3
    if character.isupper() or character in "mwMW@%":
        return 0.7
    return 0.55


def text_width(text: str, font_size: float = FONT_SIZE) -> float:
    return sum(_glyph_em(character) for character in text) * font_size


def text_height(font_size: float = FONT_SIZE) -> float:
    return font_size * LINE_HEIGHT


def _seed() -> int:
    return random.randrange(1, 2**31 - 1)


def _element(kind: str, **fields: Any) -> dict[str, Any]:
    element: dict[str, Any] = {
        "id": None,
        "type": kind,
        "x": 0,
        "y": 0,
        "width": 0,
        "height": 0,
        "angle": 0,
        "strokeColor": "#1e1e1e",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 2,
        "strokeStyle": "solid",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": None,
        "roundness": None,
        "seed": _seed(),
        "version": 1,
        "versionNonce": _seed(),
        "isDeleted": False,
        "boundElements": None,
        "updated": int(time.time() * 1000),
        "link": None,
        "locked": False,
    }
    element.update(fields)
    return element


def _bounds(element: dict[str, Any]) -> Bounds:
    x = float(element["x"])
    y = float(element["y"])
    return (x, y, x + float(element["width"]), y + float(element["height"]))


def _anchors(source: Bounds, target: Bounds) -> tuple[tuple[float, float], tuple[float, float]]:
    """Pick the two box edges an arrow crosses: right-left or bottom-top."""
    sx0, sy0, sx1, sy1 = source
    tx0, ty0, tx1, ty1 = target
    scx, scy = (sx0 + sx1) / 2, (sy0 + sy1) / 2
    tcx, tcy = (tx0 + tx1) / 2, (ty0 + ty1) / 2
    if tx0 >= sx1:
        return (sx1, scy), (tx0, tcy)
    if tx1 <= sx0:
        return (sx0, scy), (tx1, tcy)
    if ty0 >= sy1:
        return (scx, sy1), (tcx, ty0)
    return (scx, sy0), (tcx, ty1)


class Diagram:
    """Collect elements, then write the `.excalidraw` envelope."""

    def __init__(self) -> None:
        self.elements: list[dict[str, Any]] = []
        self._boxes: dict[str, dict[str, Any]] = {}
        self._ids: set[str] = set()

    def _reserve(self, wanted: str) -> str:
        candidate = wanted
        suffix = 2
        while candidate in self._ids:
            candidate = f"{wanted}-{suffix}"
            suffix += 1
        self._ids.add(candidate)
        return candidate

    def box(
        self,
        key: str,
        label: str,
        x: float,
        y: float,
        *,
        width: float | None = None,
        height: float | None = None,
        color: str = "blue",
        font_size: float = FONT_SIZE,
        shape: str = "rectangle",
    ) -> str:
        """Add a labelled shape; returns the element id (equal to `key`)."""
        if key in self._boxes:
            raise ValueError(f"duplicate box key {key!r}")
        if shape not in SHAPES:
            raise ValueError(f"unsupported shape {shape!r}; use one of {SHAPES}")
        box_width = float(
            width if width is not None else max(MIN_WIDTH, text_width(label, font_size) + 2 * PAD_X)
        )
        box_height = float(
            height if height is not None else max(MIN_HEIGHT, text_height(font_size) + 2 * PAD_Y)
        )
        element_id = self._reserve(key)
        label_id = self._reserve(f"{key}-label")
        shape_element = _element(
            shape,
            id=element_id,
            x=float(x),
            y=float(y),
            width=box_width,
            height=box_height,
            backgroundColor=COLORS.get(color, "transparent"),
            roundness={"type": 3} if shape == "rectangle" else None,
            boundElements=[{"type": "text", "id": label_id}],
        )
        label_width = text_width(label, font_size)
        label_element = _element(
            "text",
            id=label_id,
            x=float(x) + (box_width - label_width) / 2,
            y=float(y) + (box_height - text_height(font_size)) / 2,
            width=label_width,
            height=text_height(font_size),
            text=label,
            originalText=label,
            fontSize=font_size,
            fontFamily=1,
            textAlign="center",
            verticalAlign="middle",
            containerId=element_id,
            lineHeight=LINE_HEIGHT,
            autoResize=True,
        )
        self.elements.extend((shape_element, label_element))
        self._boxes[element_id] = shape_element
        return element_id

    def link(self, source: str, target: str, label: str | None = None) -> str:
        """Add an arrow between two boxes, with an optional text label."""
        for key in (source, target):
            if key not in self._boxes:
                raise KeyError(f"unknown box {key!r}; add it with box() first")
        start, end = _anchors(_bounds(self._boxes[source]), _bounds(self._boxes[target]))
        arrow_id = self._reserve(f"{source}->{target}")
        arrow = _element(
            "arrow",
            id=arrow_id,
            x=start[0],
            y=start[1],
            width=abs(end[0] - start[0]),
            height=abs(end[1] - start[1]),
            points=[[0, 0], [end[0] - start[0], end[1] - start[1]]],
            lastCommittedPoint=None,
            startBinding={"elementId": source, "focus": 0, "gap": 4},
            endBinding={"elementId": target, "focus": 0, "gap": 4},
            startArrowhead=None,
            endArrowhead="arrow",
            roundness=None,
        )
        self.elements.append(arrow)
        if label:
            label_id = self._reserve(f"{arrow_id}-label")
            mid_x = (start[0] + end[0]) / 2
            mid_y = (start[1] + end[1]) / 2
            label_width = text_width(label, NOTE_SIZE)
            # Unbound, but grouped with the arrow: Excalidraw re-centres text
            # bound to an arrow on the line itself, which strikes through the
            # label. A grouped note stays above it and still moves with it.
            arrow["groupIds"] = [arrow_id]
            self.elements.append(
                _element(
                    "text",
                    id=label_id,
                    x=mid_x - label_width / 2,
                    y=mid_y - text_height(NOTE_SIZE) - MIN_GAP,
                    width=label_width,
                    height=text_height(NOTE_SIZE),
                    text=label,
                    originalText=label,
                    fontSize=NOTE_SIZE,
                    fontFamily=1,
                    textAlign="center",
                    verticalAlign="middle",
                    containerId=None,
                    groupIds=[arrow_id],
                    lineHeight=LINE_HEIGHT,
                    autoResize=True,
                )
            )
        return arrow_id

    def note(self, text: str, x: float, y: float, *, font_size: float = NOTE_SIZE) -> None:
        """Add free text: a title, an annotation, or a legend entry."""
        self.elements.append(
            _element(
                "text",
                id=self._reserve(f"note-{uuid.uuid4().hex[:6]}"),
                x=float(x),
                y=float(y),
                width=text_width(text, font_size),
                height=text_height(font_size),
                text=text,
                originalText=text,
                fontSize=font_size,
                fontFamily=1,
                textAlign="left",
                verticalAlign="top",
                containerId=None,
                lineHeight=LINE_HEIGHT,
                autoResize=True,
            )
        )

    def title(self, text: str, x: float, y: float) -> None:
        self.note(text, x, y, font_size=TITLE_SIZE)

    def to_dict(self) -> dict[str, Any]:
        return {
            "type": "excalidraw",
            "version": 2,
            "source": "https://excalidraw.com",
            "elements": self.elements,
            "appState": APP_STATE,
            "files": {},
        }

    def save(self, path: str | Path) -> Path:
        target = Path(path)
        target.write_text(json.dumps(self.to_dict(), indent=2) + "\n", encoding="utf-8")
        return target


def _partial_overlap(first: Bounds, second: Bounds) -> bool:
    """True when two boxes collide without one fully containing the other."""
    ax0, ay0, ax1, ay1 = first
    bx0, by0, bx1, by1 = second
    if ax1 <= bx0 or bx1 <= ax0 or ay1 <= by0 or by1 <= ay0:
        return False
    first_inside = ax0 <= bx0 and ay0 <= by0 and ax1 >= bx1 and ay1 >= by1
    second_inside = bx0 <= ax0 and by0 <= ay0 and bx1 >= ax1 and by1 >= ay1
    return not (first_inside or second_inside)


def check(document: dict[str, Any]) -> list[str]:
    """Report structural problems: ids, bindings, overlaps, label overflow."""
    problems: list[str] = []
    if document.get("type") != "excalidraw":
        problems.append("envelope: type must be 'excalidraw'")
    if document.get("version") != 2:
        problems.append("envelope: version must be 2")
    elements = document.get("elements")
    if not isinstance(elements, list) or not elements:
        problems.append("envelope: elements must be a non-empty list")
        return problems

    by_id: dict[str, dict[str, Any]] = {}
    for element in elements:
        if not isinstance(element, dict):
            problems.append("element: expected a JSON object")
            continue
        element_id = element.get("id")
        if not element_id:
            problems.append("element: missing id")
            continue
        if element_id in by_id:
            problems.append(f"id {element_id!r} appears more than once")
            continue
        by_id[element_id] = element
        kind = element.get("type")
        if kind not in ELEMENT_TYPES:
            problems.append(f"{element_id}: unknown type {kind!r}")
        for field_name in ("x", "y", "width", "height"):
            if not isinstance(element.get(field_name), (int, float)):
                problems.append(f"{element_id}: {field_name} must be a number")

    shapes = [element for element in by_id.values() if element.get("type") in SHAPES]
    for index, first in enumerate(shapes):
        for second in shapes[index + 1 :]:
            try:
                collision = _partial_overlap(_bounds(first), _bounds(second))
            except (KeyError, TypeError, ValueError):
                continue
            if collision:
                problems.append(f"{first['id']} overlaps {second['id']}")

    for element in by_id.values():
        element_id = element["id"]
        for bound in element.get("boundElements") or []:
            target_id = bound.get("id") if isinstance(bound, dict) else None
            if target_id not in by_id:
                problems.append(f"{element_id}: boundElements points at missing {target_id!r}")
                continue
            target = by_id[target_id]
            if target.get("containerId") != element_id:
                problems.append(f"{target_id}: containerId must be {element_id!r}")

    for element in by_id.values():
        if element.get("type") != "text":
            continue
        container_id = element.get("containerId")
        if not container_id:
            continue
        container = by_id.get(container_id)
        if container is None:
            problems.append(f"{element['id']}: containerId {container_id!r} is missing")
            continue
        if container.get("type") not in SHAPES:
            continue
        room = float(container["width"]) - 2 * MIN_GAP
        label_width = float(element["width"])
        if label_width > room:
            problems.append(
                f"{element['id']}: label is {label_width:.0f} px wide, box leaves {room:.0f} px"
            )

    for element in by_id.values():
        if element.get("type") not in ("arrow", "line"):
            continue
        points = element.get("points")
        if not isinstance(points, list) or len(points) < 2:
            problems.append(f"{element['id']}: needs at least two points")
        for side in ("startBinding", "endBinding"):
            binding = element.get(side) or {}
            target_id = binding.get("elementId") if isinstance(binding, dict) else None
            if target_id is not None and target_id not in by_id:
                problems.append(f"{element['id']}: {side} points at missing {target_id!r}")

    return problems


def check_file(path: str | Path) -> list[str]:
    try:
        document = json.loads(Path(path).read_text(encoding="utf-8"))
    except OSError as exc:
        return [f"cannot read {path}: {exc}"]
    except json.JSONDecodeError as exc:
        return [f"{path} is not valid JSON: {exc}"]
    if not isinstance(document, dict):
        return [f"{path}: top level must be a JSON object"]
    return check(document)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Check an Excalidraw diagram file.")
    subcommands = parser.add_subparsers(dest="command", required=True)
    checker = subcommands.add_parser(
        "check", help="report broken ids, bindings, overlaps, and labels"
    )
    checker.add_argument("path", type=Path, help="the .excalidraw file to inspect")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.command != "check":
        return 2
    problems = check_file(args.path)
    if problems:
        for problem in problems:
            print(f"PROBLEM: {problem}", file=sys.stderr)
        return 1
    print(f"OK: {args.path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
