from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "scripts" / "excalidraw.py"
SPEC = importlib.util.spec_from_file_location("excalidraw", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
excalidraw = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(excalidraw)


def basic() -> "excalidraw.Diagram":
    diagram = excalidraw.Diagram()
    first = diagram.box("req", "Requirement", 40, 100)
    second = diagram.box("plan", "Planning", 320, 100, color="purple")
    diagram.link(first, second)
    return diagram


class TextMetricsTest(unittest.TestCase):
    def test_cjk_is_wider_than_latin(self):
        self.assertGreater(
            excalidraw.text_width("智能体", 16), excalidraw.text_width("agent", 16)
        )

    def test_empty_label_has_no_width(self):
        self.assertEqual(excalidraw.text_width("", 16), 0)


class BuilderTest(unittest.TestCase):
    def test_box_adds_labelled_shape(self):
        diagram = excalidraw.Diagram()
        element_id = diagram.box("req", "Requirement", 40, 100)

        self.assertEqual(element_id, "req")
        shape, label = diagram.elements
        self.assertEqual(shape["type"], "rectangle")
        self.assertEqual(shape["boundElements"], [{"type": "text", "id": label["id"]}])
        self.assertEqual(label["containerId"], "req")
        self.assertEqual(label["text"], "Requirement")
        self.assertLessEqual(label["width"], shape["width"])

    def test_duplicate_key_is_rejected(self):
        diagram = excalidraw.Diagram()
        diagram.box("req", "Requirement", 0, 0)
        with self.assertRaises(ValueError):
            diagram.box("req", "Another", 400, 0)

    def test_unknown_shape_is_rejected(self):
        with self.assertRaises(ValueError):
            excalidraw.Diagram().box("req", "Requirement", 0, 0, shape="hexagon")

    def test_link_binds_both_ends(self):
        diagram = basic()
        arrow = diagram.elements[-1]
        self.assertEqual(arrow["type"], "arrow")
        self.assertEqual(arrow["startBinding"]["elementId"], "req")
        self.assertEqual(arrow["endBinding"]["elementId"], "plan")
        self.assertEqual(arrow["points"][0], [0, 0])
        self.assertGreater(arrow["points"][1][0], 0)

    def test_link_rejects_unknown_box(self):
        diagram = excalidraw.Diagram()
        diagram.box("req", "Requirement", 0, 0)
        with self.assertRaises(KeyError):
            diagram.link("req", "missing")

    def test_labelled_link_keeps_label_above_the_line(self):
        diagram = basic()
        diagram.link("req", "plan", label="payload")
        arrow = diagram.elements[-2]
        label = diagram.elements[-1]
        self.assertIsNone(label["containerId"])
        self.assertEqual(label["groupIds"], [arrow["id"]])
        self.assertEqual(arrow["groupIds"], [arrow["id"]])
        self.assertLess(label["y"] + label["height"], arrow["y"])

    def test_arrow_ids_stay_unique(self):
        diagram = basic()
        diagram.link("req", "plan")
        arrow_ids = [
            element["id"] for element in diagram.elements if element["type"] == "arrow"
        ]
        self.assertEqual(len(arrow_ids), len(set(arrow_ids)))

    def test_note_and_title_are_unbound_text(self):
        diagram = excalidraw.Diagram()
        diagram.title("Title", 0, 0)
        diagram.note("Supporting detail", 0, 40)
        self.assertTrue(all(element["containerId"] is None for element in diagram.elements))
        self.assertEqual(diagram.elements[0]["fontSize"], excalidraw.TITLE_SIZE)


class CheckTest(unittest.TestCase):
    def test_fresh_diagram_is_clean(self):
        self.assertEqual(excalidraw.check(basic().to_dict()), [])

    def test_labelled_arrow_is_clean(self):
        diagram = basic()
        diagram.link("req", "plan", label="payload")
        self.assertEqual(excalidraw.check(diagram.to_dict()), [])

    def test_duplicate_id_is_reported(self):
        document = basic().to_dict()
        document["elements"][1]["id"] = document["elements"][0]["id"]
        problems = excalidraw.check(document)
        self.assertTrue(any("more than once" in problem for problem in problems))

    def test_partial_overlap_is_reported(self):
        document = {
            "type": "excalidraw",
            "version": 2,
            "elements": [
                excalidraw._element("rectangle", id="a", x=0, y=0, width=100, height=100),
                excalidraw._element("rectangle", id="b", x=80, y=80, width=100, height=100),
            ],
        }
        problems = excalidraw.check(document)
        self.assertTrue(any("a overlaps b" in problem for problem in problems))

    def test_contained_box_is_not_an_overlap(self):
        document = {
            "type": "excalidraw",
            "version": 2,
            "elements": [
                excalidraw._element("rectangle", id="boundary", x=0, y=0, width=400, height=300),
                excalidraw._element("rectangle", id="node", x=40, y=40, width=100, height=60),
            ],
        }
        self.assertEqual(excalidraw.check(document), [])

    def test_label_wider_than_box_is_reported(self):
        document = basic().to_dict()
        document["elements"][0]["width"] = 40
        problems = excalidraw.check(document)
        self.assertTrue(any("box leaves" in problem for problem in problems))

    def test_missing_binding_target_is_reported(self):
        document = basic().to_dict()
        document["elements"].pop(1)
        problems = excalidraw.check(document)
        self.assertTrue(any("missing" in problem for problem in problems))

    def test_bad_envelope_is_reported(self):
        problems = excalidraw.check({"type": "drawing", "version": 1, "elements": []})
        self.assertEqual(len(problems), 3)


class CliTest(unittest.TestCase):
    def _write(self, directory: str, document: dict) -> Path:
        path = Path(directory) / "diagram.excalidraw"
        path.write_text(json.dumps(document), encoding="utf-8")
        return path

    def test_clean_file_exits_zero(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write(directory, basic().to_dict())
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "check", str(path)],
                capture_output=True,
                text=True,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("OK", result.stdout)

    def test_broken_file_exits_one(self):
        document = basic().to_dict()
        document["elements"].append(dict(document["elements"][0]))
        with tempfile.TemporaryDirectory() as directory:
            path = self._write(directory, document)
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "check", str(path)],
                capture_output=True,
                text=True,
                check=False,
            )
        self.assertEqual(result.returncode, 1)
        self.assertIn("PROBLEM", result.stderr)

    def test_save_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = basic().save(Path(directory) / "diagram.excalidraw")
            saved = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(saved["type"], "excalidraw")
        self.assertEqual(saved["version"], 2)
        self.assertEqual(saved["files"], {})


if __name__ == "__main__":
    unittest.main()
