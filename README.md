# 🐍 Python Academy

A local, interactive course in **Python fundamentals for machine learning** —
built Codecademy-style. You read a short walkthrough, run a worked example, then
solve an exercise in a real editor. Your code is executed and checked
automatically, and progress is saved between sessions.

It is aimed at someone who can already write variables, loops, `if`/`else` and
simple functions (e.g. from physics scripts) and wants the **intermediate + OOP
concepts that ML code relies on**. Examples mix physics framing with the
occasional ML-flavoured motivation.

**18 modules / 101 lessons** (including 18 capstone challenges), roughly
**10–12 hours** end to end.

## Quick start

```bash
cd python-academy
pip install -r requirements.txt      # flask, numpy
python app.py                        # then open http://localhost:5001
```

On Windows, double-click **`run.bat`**. It runs on port **5001**, so it can run
at the same time as Pandas Academy (port 5000).

## How a lesson works

- Read the **concept**, run the **Example**, then solve **Your task**.
- Buttons: **Run** (`Ctrl/Cmd+Enter`), **Check answer**, **Show solution**,
  **Reset code**. Collapse the lesson list with **☰** (`Ctrl/Cmd+B`).
- Most exercises ask you to assign your answer to **`result`**.
- For "define a function / class" exercises, the checker **exercises your
  definition** (it calls your function or builds your class and tests its
  behaviour) rather than comparing one value — so there are many correct ways to
  get there.
- Each module ends with a **★ Challenge**: harder, less-guided, and
  **cumulative** (it reuses skills from earlier modules).

## Curriculum

**Phase 1 — Idioms you can't skip**
1. Idioms & Gotchas (mutability/aliasing, unpacking, truthiness, slicing)
2. Collections (list/tuple/dict/set)
3. Comprehensions

**Phase 2 — Functions, properly**
4. Functions (defaults, `*args`/`**kwargs`, scope, purity)
5. Lambdas & functional tools (`sorted` key, `map`/`filter`, `zip`/`enumerate`)
6. Type hints

**Phase 3 — Iteration**
7. Iterators & Generators (the mental model behind data loaders)

**Phase 4 — Object-Oriented Programming**
8. Classes 101 · 9. Dunder methods · 10. Class vs instance attributes ·
11. Inheritance & composition · 12. `@property` & encapsulation · 13. Dataclasses

**Phase 5 — Real-world code**
14. Errors & exceptions · 15. Files & context managers · 16. Modules & imports

**Phase 6 — Bridge to ML**
17. Decorators · 18. NumPy thinking (vectorisation, broadcasting, axes)

## How your code runs

The Flask server executes your code in a fresh namespace each time. Some lessons
provide "given" variables via a hidden `setup` step; class/function lessons run a
hidden `check_code` step afterwards that exercises what you defined. It binds to
`localhost` only and is **not sandboxed** — run it on your own machine only.

## Project layout

```
python-academy/
├── app.py              Flask server: run + behavioural checker
├── curriculum.py       All lesson content
├── test_curriculum.py  Validates every reference solution (run after edits)
├── templates/index.html
├── static/style.css, app.js
└── progress.json       Your saved progress (created on first completion)
```

Made a content change? Re-run `python test_curriculum.py` to confirm every
reference solution still passes.
