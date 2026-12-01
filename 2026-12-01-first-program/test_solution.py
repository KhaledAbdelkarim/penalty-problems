"""Checks solution.py for the 'My first program' problem.

Run locally:  pytest -q   (inside this folder)
Also runs automatically on GitHub every time you push.
"""
import contextlib
import io
import os
import runpy
from pathlib import Path

HERE = Path(__file__).parent
FILE = HERE / os.environ.get("SOLUTION_FILE", "solution.py")


def run():
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        env = runpy.run_path(str(FILE))
    return env, out.getvalue().strip().splitlines()


def test_variables_exist():
    env, _ = run()
    assert isinstance(env.get("name"), str) and env["name"], "Create a variable `name` with your name"
    assert isinstance(env.get("age"), int), "Create a variable `age` with a whole number"
    assert env.get("a") == 7 and env.get("b") == 2, "Create a = 7 and b = 2"


def test_greeting_lines():
    env, lines = run()
    assert len(lines) == 7, f"Expected 7 printed lines, got {len(lines)}"
    assert lines[0] == f"Hello, my name is {env['name']}.", "Line 1 should be: Hello, my name is <name>."
    assert lines[1] == f"Next year I will be {env['age'] + 1}.", "Line 2 should be: Next year I will be <age + 1>."


def test_math_lines():
    _, lines = run()
    assert len(lines) == 7, f"Expected 7 printed lines, got {len(lines)}"
    expected = ["sum: 9", "difference: 5", "product: 14", "a // b: 3", "a % b: 1"]
    assert lines[2:] == expected, f"Lines 3 to 7 should be {expected}"
