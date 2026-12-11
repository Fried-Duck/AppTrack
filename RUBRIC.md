# Course Rubric Checklist

Status: ✅ met · 🟡 partly met · ⬜ not yet

| # | Requirement | Status | Where it's met / what's left |
|---|-------------|--------|------------------------------|
| 1 | Documentation: comments explaining the code | ⬜ | No comments yet. Add comments to `models.py` and later files. |
| 2 | Variables: various data types, at least one list/tuple/set | 🟡 | `STATUSES` tuple and strings/dates in `models.py`. Still need an int and a float. |
| 3 | Expressions: arithmetic, assignment, boolean | 🟡 | Assignment and boolean in `models.py` (`__init__`). Arithmetic still needed (e.g. days since applied). |
| 4 | Types: multiple types, type casting where needed | ⬜ | Casting still needed (e.g. reading dates/ints from a file). |
| 5 | Logical expressions: and/or/not used multiple times, usefully | 🟡 | `or`/`not` in `models.py` (name check, default date). Needs more uses, including `and`. |
| 6 | Lists/Sequence with methods | 🟡 | `STATUSES` tuple and `.strip()` on strings. List methods (`append`, `sort`, ...) still needed. |
| 7 | Branching: multiple ifs with elif/else | 🟡 | Two `if` checks in `Application.__init__`. No `elif`/`else` yet. |
| 8 | Loops: multiple, meaningful | ⬜ | None yet. |
| 9 | Dictionaries: keys used to access values | 🟡 | `Application.to_dict()` builds one. Need code that reads values by key. |
| 10 | Input/Try: operators, variables, constants in expressions | ⬜ | None yet. |
| 11 | Functions: at least 5 created and called | 🟡 | `__init__`, `__repr__`, `is_active`, `to_dict` in `models.py`. Called in `test_models.py`. Need more functions called from the app. |
| 12 | Testing: tangible tests | ✅ | `test_models.py`: 10 pytest tests with `assert`. Run with `.venv/bin/python -m pytest -v`. |
| 13 | Nesting: loop in loop, branch in loop, etc. | ⬜ | None yet. |
| 14 | Files: read/write with a real purpose | ⬜ | Planned: save/load applications as CSV using `to_dict()`. |
| 15 | Advanced features: break/continue, modules, comprehensions, recursion, or classes | ✅ | User-created class `Application` in the user-created module `models.py`, imported by `test_models.py`. |
