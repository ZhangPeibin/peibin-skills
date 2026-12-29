import unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from render_terminal import render, width

class Terminal(unittest.TestCase):
    def test_width(self):
        self.assertEqual(width('审批 e\u0301'),6)
    def test_boxes(self):
        lines=list(render(dict(type='flow',items=['审批','API']),80))
        self.assertEqual({width(x) for x in lines if '↓' not in x},{8})
    def test_narrow(self):
        lines=list(render(dict(type='sequence',items=[['甲','API','查询状态']]),12))
        self.assertEqual(lines,['甲 → API','  查询状态'])
    def test_controls(self):
        with self.assertRaises(ValueError):
            width('a\tb')
