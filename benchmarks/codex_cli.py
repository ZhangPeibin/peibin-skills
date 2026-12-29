"""Run one independent Codex CLI turn per measurement."""

import json
import subprocess
import tempfile


def parse_events(stdout):
    answers = []
    tokens = 0
    completed = False
    for line in stdout.splitlines():
        event = json.loads(line)
        kind = event["type"]
        if kind == "turn.failed":
            raise RuntimeError(str(event.get("error", event.get("message"))))
        if kind == "item.completed":
            item = event["item"]
            if item["type"] == "agent_message":
                answers.append(item["text"])
            elif item["type"] == "error":
                print("Codex diagnostic:", item.get("message", "unknown")[:200])
            elif item["type"] != "reasoning":
                raise RuntimeError(f"Unexpected tool activity: {item['type']}")
        if kind == "turn.completed":
            usage = event["usage"]
            tokens += usage["input_tokens"] + usage["output_tokens"]
            completed = True
    if not completed or not answers:
        raise RuntimeError("Incomplete Codex response")
    return answers[-1], tokens


def request(model, system, prompt):
    command = [
        "codex",
        "exec",
        "--json",
        "--ephemeral",
        "--skip-git-repo-check",
        "--ignore-user-config",
        "--no-read-memories",
        "--no-subagents",
        "--sandbox",
        "read-only",
        "--web-search",
        "disabled",
        "--disable",
        "shell_tool",
        "--disable",
        "apps",
        "--disable",
        "plugins",
        "--enable",
        "skip_host_skill_discovery",
    ]
    if model != "default":
        command.extend(["--model", model])
    command.append("-")
    with tempfile.TemporaryDirectory() as cwd:
        result = subprocess.run(
            command,
            check=False,
            cwd=cwd,
            text=True,
            capture_output=True,
            input=f"{system}\n\nUser task follows.\n{prompt}",
            timeout=180,
        )
    if result.returncode:
        for line in reversed(result.stdout.splitlines()):
            event = json.loads(line)
            if event.get("type") in ("turn.failed", "error"):
                raise RuntimeError(
                    str(event.get("error") or event.get("message"))[:600]
                )
        raise RuntimeError(result.stderr[:600])
    return (*parse_events(result.stdout), model)
