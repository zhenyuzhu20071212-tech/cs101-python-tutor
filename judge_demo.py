#!/usr/bin/env python3
"""Minimal stdin/stdout judge harness, mirroring the tutor site's grader.

The CS101 tutor site runs learner code in an in-browser Python sandbox
and compares stdout against expected output per test case. This script
is the same idea in miniature, usable from the command line:

    python3 judge_demo.py SOLUTION.py CASES.json

CASES.json is a list of {"stdin": "...", "expected": "..."} objects.
For each case the solution is run in a subprocess with a timeout, its
stdout is compared with the expected output (trailing whitespace per
line ignored), and a per-case verdict is printed:

    Case 1: AC
    Case 2: WA  (expected '14', got '13')
    Case 3: TLE (timeout after 2.0s)
    Case 4: RE  (exit code 1)

Run without arguments for a built-in demo (a recursive-function
solution judged on three cases, one deliberately wrong).
"""

import json
import subprocess
import sys
import tempfile
import os

TIMEOUT_SECONDS = 2.0


def normalize(text: str) -> str:
    """Strip trailing whitespace per line and drop trailing blank lines."""
    lines = [line.rstrip() for line in text.splitlines()]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def judge_case(solution_path: str, stdin_data: str, expected: str) -> str:
    """Run one case; return a verdict string."""
    try:
        proc = subprocess.run(
            [sys.executable, solution_path],
            input=stdin_data,
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        return f"TLE (timeout after {TIMEOUT_SECONDS}s)"
    if proc.returncode != 0:
        last = proc.stderr.strip().splitlines()[-1] if proc.stderr.strip() else ""
        return f"RE (exit code {proc.returncode}: {last})"
    got = normalize(proc.stdout)
    want = normalize(expected)
    if got == want:
        return "AC"
    return f"WA (expected {want!r}, got {got!r})"


def judge(solution_path: str, cases) -> int:
    """Judge all cases; return process exit code (0 = all AC)."""
    all_ac = True
    for i, case in enumerate(cases, start=1):
        verdict = judge_case(solution_path, case.get("stdin", ""), case["expected"])
        print(f"Case {i}: {verdict}")
        if verdict != "AC":
            all_ac = False
    print("All cases passed." if all_ac else "Some cases failed.")
    return 0 if all_ac else 1


DEMO_SOLUTION = """\
import sys

def f(x):
    if x == 1:
        return 10
    return f(x - 1) + 2

print(f(int(sys.stdin.read().strip())))
"""

DEMO_CASES = [
    {"stdin": "1\n", "expected": "10"},
    {"stdin": "3\n", "expected": "14"},
    {"stdin": "9\n", "expected": "26"},
    {"stdin": "5\n", "expected": "999"},  # deliberately wrong -> WA
]


def demo() -> int:
    print("Demo: judging a recursive f(x) solution on 4 cases "
          "(case 4 is deliberately wrong).\n")
    with tempfile.TemporaryDirectory() as tmp:
        sol = os.path.join(tmp, "solution.py")
        with open(sol, "w", encoding="utf-8") as fh:
            fh.write(DEMO_SOLUTION)
        return judge(sol, DEMO_CASES)


def main(argv) -> int:
    if len(argv) == 1:
        return demo()
    if len(argv) != 3:
        print(__doc__)
        return 2
    solution_path, cases_path = argv[1], argv[2]
    with open(cases_path, encoding="utf-8") as fh:
        cases = json.load(fh)
    return judge(solution_path, cases)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
