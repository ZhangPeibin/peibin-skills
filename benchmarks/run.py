"""Offline calibration by default. Live requests require explicit opt-in."""

import argparse
import hashlib
import json
import os
import statistics
import subprocess
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import codex_cli
from cases import FIXTURES, ROOT, cases, fixtures, score

ARMS = ("baseline", "main", "candidate")


def instructions(skill, arm, ref):
    prefix = "This is an offline exercise. No tools or files are available. Follow the user's output format."
    if arm == "baseline":
        return prefix
    files = ["SKILL.md"]
    if skill == "tdd":
        files += ["tests.md", "mocking.md"]
    for file in files:
        path = f"skills/engineering/{skill}/{file}"
        if skill == "code-review":
            active = (
                (ROOT / path).is_file()
                if arm == "candidate"
                else subprocess.run(
                    ["git", "cat-file", "-e", f"{ref}:{path}"],
                    check=False,
                    cwd=ROOT,
                    stderr=subprocess.DEVNULL,
                ).returncode == 0
            )
            if not active:
                path = f"archive/{path}.archived"
        content = (
            (ROOT / path).read_text()
            if arm == "candidate"
            else subprocess.check_output(
                ["git", "show", f"{ref}:{path}"], cwd=ROOT, text=True
            )
        )
        prefix += f"\n{file}\n{content}"
    if skill == "handoff":
        prefix += "\nExplicit invocation: $handoff --compact --artifact-only. Validation is external."
    return prefix


def request(model, system, prompt):
    payload = {
        "model": model,
        "messages": [
            {"role": "developer", "content": system},
            {"role": "user", "content": prompt},
        ],
    }
    req = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"],
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=120) as response:
        data = json.load(response)
    return (
        data["choices"][0]["message"]["content"] or "",
        data["usage"]["total_tokens"],
        data["model"],
    )


def report(rows):
    print("skill arm passed/total mean_tokens mean_seconds")
    for skill, arm in sorted({(r["skill"], r["arm"]) for r in rows}):
        group = [r for r in rows if (r["skill"], r["arm"]) == (skill, arm)]
        print(
            skill,
            arm,
            f"{sum(r['pass'] for r in group)}/{len(group)}",
            round(statistics.mean(r["tokens"] for r in group)),
            round(statistics.mean(r["seconds"] for r in group), 2),
        )


def calibrate(tasks):
    source = fixtures()
    passed = 0
    count = 0
    for skill, name, _, key in tasks:
        if skill != "handoff":
            continue
        run_id = source[name]["latest_result"]["run_id"]
        (artifact,) = (FIXTURES / "forward_artifacts").glob(f"{run_id}-*.md")
        result = score(skill, key, artifact.read_text())
        passed += result["pass"]
        count += 1
        if not result["pass"]:
            print(name, result)
    if count:
        print(f"Historical handoff artifacts passing fact checks: {passed}/{count}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runner", choices=["api", "codex"], default="api")
    parser.add_argument("--model", help="Opt in to live API calls with this model")
    parser.add_argument("--ref", default="main")
    parser.add_argument("--jobs", type=int, choices=(1, 2, 3), default=1)
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--skill", choices=["handoff", "code-review", "tdd"])
    parser.add_argument("--case")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    tasks = [
        t
        for t in cases()
        if (not args.skill or t[0] == args.skill)
        and (not args.case or args.case == t[1])
    ]
    if not tasks or args.repeat < 1:
        parser.error("Select at least one case and a positive repetition count")
    ref = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", args.ref + "^{commit}"],
        cwd=ROOT,
        text=True,
    ).strip()
    systems = {
        (s, a): instructions(s, a, ref) for s in {t[0] for t in tasks} for a in ARMS
    }
    print(
        f"{len(tasks)} cases x 3 arms x {args.repeat} repeats = {len(tasks) * 3 * args.repeat} planned calls"
    )
    print("Reference:", ref)
    if not args.model:
        print("Offline only. No model calls.")
        calibrate(tasks)
        return
    if not args.out:
        parser.error("Live runs require --out")
    if args.runner == "api" and not os.getenv("OPENAI_API_KEY"):
        parser.error("Live runs require --out and OPENAI_API_KEY")
    execute = codex_cli.request if args.runner == "codex" else request

    def measure(system, prompt):
        start = time.monotonic()
        answer, tokens, model = execute(args.model, system, prompt)
        return answer, tokens, model, time.monotonic() - start

    rows = []
    with args.out.open("x") as output, ThreadPoolExecutor(args.jobs) as pool:
        for rep in range(args.repeat):
            for index, (skill, name, prompt, key) in enumerate(tasks):
                offset = (index + rep) % len(ARMS)
                arms = ARMS[offset:] + ARMS[:offset]
                for pos in range(0, len(arms), args.jobs):
                    batch = {
                        pool.submit(measure, systems[skill, a], prompt): a
                        for a in arms[pos : pos + args.jobs]
                    }
                    errors = []
                    for done in as_completed(batch):
                        arm = batch[done]
                        system = systems[skill, arm]
                        try:
                            answer, tokens, model, seconds = done.result()
                        except (
                            RuntimeError,
                            OSError,
                            subprocess.TimeoutExpired,
                            ValueError,
                            KeyError,
                        ) as exc:
                            errors.append(
                                f"{skill}/{name} {arm} round {rep + 1} failed: {exc}\n"
                            )
                            continue
                        row = dict(
                            runner=args.runner,
                            jobs=args.jobs,
                            skill=skill,
                            case=name,
                            arm=arm,
                            repeat=rep + 1,
                            ref=ref,
                            model=model,
                            tokens=tokens,
                            seconds=seconds,
                            input_hash=hashlib.sha256(
                                (system + "\0" + prompt).encode()
                            ).hexdigest(),
                            answer=answer,
                            **score(skill, key, answer),
                        )
                        rows.append(row)
                        print(json.dumps(row), file=output, flush=True)
                    if errors:
                        parser.exit(1, "".join(errors))
    report(rows)


if __name__ == "__main__":
    main()
