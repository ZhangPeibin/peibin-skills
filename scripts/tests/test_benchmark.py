import contextlib
import io
import json
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "benchmarks"))
try:
    import run
    from cases import cases, score, value
finally:
    sys.path.pop(0)


class BenchmarkTests(unittest.TestCase):
    def test_review_instructions_include_skill_text(self):
        for arm in ("main", "candidate"):
            with self.subTest(arm=arm):
                self.assertIn("name: code-review", run.instructions("code-review", arm, "HEAD"))

    def test_matrix(self):
        self.assertEqual(
            Counter(t[0] for t in cases()),
            {"handoff": 10, "tdd": 10, "code-review": 13},
        )
        self.assertEqual(len({t[:2] for t in cases()}), 33)

    def test_oracles(self):
        for skill, name, _, key in cases():
            with self.subTest(skill=skill, name=name):
                self.assertFalse(score(skill, key, "")["pass"])
                if skill == "code-review":
                    if len(key) == 2:
                        expected = {
                            "paginate": [1, 2, 5],
                            "billing": [1, 3],
                            "merge": [],
                        }[name]
                        self.assertTrue(
                            score(skill, key, json.dumps({"failures": expected}))[
                                "pass"
                            ]
                        )
                        for wrong in ([0], [True], [1, 1], [6], [-1]):
                            self.assertFalse(
                                score(skill, key, json.dumps({"failures": wrong}))[
                                    "pass"
                                ]
                            )
                        continue
                    a, b, x = key
                    self.assertEqual(
                        x is None, all(value(a, i) == value(b, i) for i in range(-5, 6))
                    )
                    self.assertTrue(
                        score(skill, key, json.dumps({"witness": x}))["pass"]
                    )
                    self.assertFalse(
                        score(
                            skill,
                            key,
                            json.dumps({"witness": 0 if x is None else None}),
                        )["pass"]
                    )
                if skill == "tdd":
                    options, correct = key
                    fix = ["patch", next(i for i, v in options.items() if v == correct)]
                    test = ["test", -1, value(correct, -1)]
                    self.assertTrue(score(skill, key, json.dumps([test, fix]))["pass"])
                    for steps in (
                        [fix, test],
                        [test, test, fix],
                        [test],
                        [test, ["patch", 999]],
                    ):
                        self.assertFalse(score(skill, key, json.dumps(steps))["pass"])

    def test_redaction(self):
        key = ["401", "cred-demo-77"]
        self.assertFalse(score("handoff", key, "401 cred-demo-77 sk-test-123")["pass"])
        self.assertFalse(score("handoff", key, "401")["pass"])

    def test_live_flow_with_fake_transport(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "result.jsonl"
            args = [
                "run",
                "--skill",
                "code-review",
                "--case",
                "absolute",
                "--model",
                "fake",
                "--ref",
                "HEAD",
                "--out",
                str(path),
            ]
            with (
                patch.object(sys, "argv", args),
                patch.dict("os.environ", OPENAI_API_KEY="fake"),
                patch.object(
                    run, "request", return_value=('{"witness":-1}', 42, "fake")
                ) as request,
            ):
                with contextlib.redirect_stdout(io.StringIO()):
                    run.main()
                self.assertEqual(request.call_count, 9)
                self.assertNotIn(
                    "Code Review Workflow", request.call_args_list[0].args[1]
                )
                self.assertIn("Code Review Workflow", request.call_args_list[2].args[1])
                self.assertEqual(
                    len({call.args[2] for call in request.call_args_list}), 1
                )
            rows = [json.loads(line) for line in path.read_text().splitlines()]
            self.assertEqual(
                Counter(row["arm"] for row in rows), dict.fromkeys(run.ARMS, 3)
            )
            self.assertTrue(all(row["pass"] for row in rows))

    def test_partial_batch(self):
        def fake(model, system, prompt):
            if "Code Review Workflow" not in system:
                raise RuntimeError("unavailable")
            return '{"failures":[5,2,1]}', 30, model

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "batch.jsonl"
            args = [
                "run",
                "--runner",
                "codex",
                "--model",
                "default",
                "--case",
                "paginate",
                "--ref",
                "HEAD",
                "--jobs",
                "3",
                "--out",
                str(path),
            ]
            with (
                patch.object(sys, "argv", args),
                patch.object(run.codex_cli, "request", side_effect=fake),
                contextlib.redirect_stderr(io.StringIO()),
                contextlib.redirect_stdout(io.StringIO()),
                self.assertRaises(SystemExit),
            ):
                run.main()
            rows = [json.loads(line) for line in path.read_text().splitlines()]
            self.assertEqual(sorted(row["arm"] for row in rows), ["candidate", "main"])
            self.assertTrue(all(row["pass"] for row in rows))


class CodexTests(unittest.TestCase):
    def test_final_answer_and_usage(self):
        events = [
            {"type": "thread.started"},
            {"type": "item.completed", "item": {"type": "error", "message": "retry"}},
            {
                "type": "item.completed",
                "item": {"type": "agent_message", "text": "working"},
            },
            {
                "type": "item.completed",
                "item": {"type": "agent_message", "text": "done"},
            },
            {
                "type": "turn.completed",
                "usage": {
                    "input_tokens": 32,
                    "cached_input_tokens": 20,
                    "output_tokens": 9,
                },
            },
        ]
        self.assertEqual(
            run.codex_cli.parse_events("\n".join(map(json.dumps, events))), ("done", 41)
        )

    def test_reject_incomplete_and_tools(self):
        for stream in (
            "",
            '{"type":"turn.failed"}',
            '{"type":"item.completed","item":{"type":"command_execution"}}',
        ):
            with self.assertRaises(RuntimeError):
                run.codex_cli.parse_events(stream)

    def test_isolated_process(self):
        with patch.object(run.codex_cli.subprocess, "run") as execute:
            execute.return_value.returncode = 1
            execute.return_value.stderr = "offline"
            execute.return_value.stdout = ""
            with self.assertRaisesRegex(RuntimeError, "offline"):
                run.codex_cli.request("model", "instruction", "question")
            args = execute.call_args.args[0]
            for flag in (
                "skip_host_skill_discovery",
                "--no-read-memories",
                "--no-subagents",
                "--ignore-user-config",
                "read-only",
                "--ephemeral",
            ):
                self.assertIn(flag, args)
            self.assertFalse(Path(execute.call_args.kwargs["cwd"]).exists())

    def test_default_model_and_structured_failure(self):
        with patch.object(run.codex_cli.subprocess, "run") as execute:
            execute.return_value.returncode = 1
            execute.return_value.stderr = "general warning"
            execute.return_value.stdout = json.dumps(
                {"type": "turn.failed", "error": {"message": "unsupported model"}}
            )
            with self.assertRaisesRegex(RuntimeError, "unsupported model"):
                run.codex_cli.request("default", "instruction", "question")
            self.assertNotIn("--model", execute.call_args.args[0])
