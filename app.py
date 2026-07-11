"""Python Academy - a local, interactive course in Python fundamentals for ML.

Run:  python app.py    then open  http://localhost:5000

The app executes the Python you write, shows the output notebook-style, and
checks your answer against a reference solution.

Engine notes (how this differs from a value-only checker):
  * `setup`      - code run BEFORE your code, to provide "given" variables.
  * `check_code` - code run AFTER your code, to *exercise* what you defined
                   (e.g. instantiate your class and call a method) and assign
                   `result`. This is what lets us grade "define a class/function"
                   exercises by behaviour, not by string-matching.
"""
from __future__ import annotations

import ast
import io
import traceback
from contextlib import redirect_stdout

from flask import Flask, jsonify, request, send_from_directory

import os
from curriculum import MODULES, lesson_index

try:
    import numpy as _np  # used only by the comparator for array answers
except Exception:  # pragma: no cover
    _np = None

HERE = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(HERE, "progress.json")

app = Flask(__name__, static_folder="static", static_url_path="/static")
LESSONS = lesson_index(MODULES)


# --------------------------------------------------------------------------- #
# Execution                                                                   #
# --------------------------------------------------------------------------- #
def base_env() -> dict:
    return {"__builtins__": __builtins__}


def exec_plain(code: str, env: dict) -> None:
    if code:
        exec(compile(code, "<segment>", "exec"), env)


def run_user_code(code: str, env: dict):
    """Execute code, returning (stdout_text, repr_of_last_expression_or_None).

    Mimics a Jupyter cell: a trailing bare expression is captured and shown.
    """
    buf = io.StringIO()
    tree = ast.parse(code)
    last_expr = None
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        last_expr = ast.Expression(tree.body.pop().value)
        ast.copy_location(last_expr, last_expr.body)

    result_repr = None
    with redirect_stdout(buf):
        exec(compile(tree, "<lesson>", "exec"), env)
        if last_expr is not None:
            value = eval(compile(last_expr, "<lesson>", "eval"), env)
            if value is not None:
                result_repr = repr(value)
    return buf.getvalue(), result_repr


# --------------------------------------------------------------------------- #
# Answer comparison (no pandas here - plain Python + optional numpy)          #
# --------------------------------------------------------------------------- #
def values_match(got, expected) -> bool:
    if expected is None:
        return got is None

    if _np is not None and isinstance(expected, _np.ndarray):
        got_arr = _np.asarray(got)
        if got_arr.shape != expected.shape:
            return False
        if _np.issubdtype(expected.dtype, _np.number):
            return bool(_np.allclose(got_arr, expected, equal_nan=True))
        return bool(_np.array_equal(got_arr, expected))

    if isinstance(expected, bool):
        return isinstance(got, bool) and got == expected
    if isinstance(expected, float):
        try:
            import math
            return math.isclose(float(got), expected, rel_tol=1e-9, abs_tol=1e-9)
        except (TypeError, ValueError):
            return False
    if isinstance(expected, int):
        return isinstance(got, (int, bool)) and got == expected
    if isinstance(expected, str):
        return got == expected

    if isinstance(expected, (list, tuple)):
        if not isinstance(got, type(expected)) or len(got) != len(expected):
            return False
        return all(values_match(g, e) for g, e in zip(got, expected))
    if isinstance(expected, set):
        return isinstance(got, set) and got == expected
    if isinstance(expected, dict):
        if not isinstance(got, dict) or set(got) != set(expected):
            return False
        return all(values_match(got[k], expected[k]) for k in expected)

    return got == expected


def _short_repr(value, limit=2500):
    try:
        text = repr(value)
    except Exception:
        text = "<unreprable value>"
    return text if len(text) <= limit else text[:limit] + "\n... (truncated)"


def check_answer(lesson: dict, user_code: str):
    expects = lesson.get("expects", "result")
    setup = lesson.get("setup", "")
    check_code = lesson.get("check_code", "")

    # Reference answer.
    sol_env = base_env()
    exec_plain(setup, sol_env)
    run_user_code(lesson["solution"], sol_env)
    exec_plain(check_code, sol_env)
    if expects not in sol_env:
        return {"passed": False, "message": f"(internal) solution did not define '{expects}'."}
    expected = sol_env[expects]

    # Learner answer.
    user_env = base_env()
    exec_plain(setup, user_env)
    try:
        run_user_code(user_code, user_env)
        exec_plain(check_code, user_env)
    except Exception:
        return {
            "passed": False,
            "message": "Your code raised an error:\n" + traceback.format_exc(limit=1),
        }

    if expects not in user_env:
        msg = (f"I couldn't find `{expects}`. Make sure you assign your answer to "
               f"`{expects}`.") if not check_code else \
              ("Your code ran, but the check couldn't find what it needed - make "
               "sure you defined everything the task asked for (with the exact names).")
        return {"passed": False, "message": msg}

    if values_match(user_env[expects], expected):
        return {"passed": True, "message": "Correct! Nicely done."}

    return {
        "passed": False,
        "message": "Not quite - your answer doesn't match what's expected yet.",
        "expected_repr": _short_repr(expected),
        "got_repr": _short_repr(user_env[expects]),
    }


# --------------------------------------------------------------------------- #
# Progress persistence                                                        #
# --------------------------------------------------------------------------- #
import json


def read_progress() -> dict:
    if os.path.exists(PROGRESS_FILE):
        try:
            with open(PROGRESS_FILE, "r", encoding="utf-8") as fh:
                return json.load(fh)
        except (json.JSONDecodeError, OSError):
            return {}
    return {}


def write_progress(data: dict) -> None:
    with open(PROGRESS_FILE, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)


# --------------------------------------------------------------------------- #
# Routes                                                                       #
# --------------------------------------------------------------------------- #
@app.route("/")
def index():
    return send_from_directory(os.path.join(HERE, "templates"), "index.html")


@app.route("/api/curriculum")
def api_curriculum():
    payload = []
    for module in MODULES:
        lessons = []
        for ls in module["lessons"]:
            lessons.append(
                {
                    "id": ls["id"],
                    "title": ls["title"],
                    "kind": ls.get("kind", "lesson"),
                    "concept": ls["concept"],
                    "example": ls.get("example", ""),
                    "instructions": ls["instructions"],
                    "starter": ls.get("starter", ""),
                    "solution": ls["solution"],
                    "hint": ls.get("hint", ""),
                    "provides": ls.get("provides", ""),
                }
            )
        payload.append(
            {"id": module["id"], "title": module["title"],
             "summary": module.get("summary", ""), "lessons": lessons}
        )
    return jsonify({"modules": payload, "progress": read_progress()})


@app.route("/api/run", methods=["POST"])
def api_run():
    body = request.get_json(force=True)
    lesson = LESSONS.get(body.get("lesson_id"))
    env = base_env()
    if lesson and lesson.get("setup"):
        try:
            exec_plain(lesson["setup"], env)
        except Exception:
            return jsonify({"ok": False, "error": traceback.format_exc(limit=2)})
    try:
        out, last_repr = run_user_code(body.get("code", ""), env)
        return jsonify({"ok": True, "stdout": out, "result": last_repr})
    except Exception:
        return jsonify({"ok": False, "error": traceback.format_exc(limit=2)})


@app.route("/api/check", methods=["POST"])
def api_check():
    body = request.get_json(force=True)
    lesson = LESSONS.get(body.get("lesson_id"))
    if lesson is None:
        return jsonify({"passed": False, "message": "Unknown lesson."}), 404
    return jsonify(check_answer(lesson, body.get("code", "")))


@app.route("/api/progress", methods=["POST"])
def api_progress():
    body = request.get_json(force=True)
    lesson_id = body.get("lesson_id")
    data = read_progress()
    if bool(body.get("completed", True)):
        data[lesson_id] = True
    else:
        data.pop(lesson_id, None)
    write_progress(data)
    return jsonify({"ok": True, "progress": data})


@app.route("/api/progress/reset", methods=["POST"])
def api_progress_reset():
    write_progress({})
    return jsonify({"ok": True, "progress": {}})


if __name__ == "__main__":
    print("Python Academy running at  http://localhost:5001")
    app.run(debug=False, port=5001)
