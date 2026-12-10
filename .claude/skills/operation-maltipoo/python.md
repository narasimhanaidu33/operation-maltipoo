# Python setup

Operation Maltipoo generates Python codebases only. The codebase must build and test with
one command, with no network access beyond installing pytest once.

- Python 3.10+. App code uses the standard library only.
- Tests: `pytest`, the only dependency, listed in `requirements-dev.txt`.
- Layout: `src/<package>/...`, `tests/test_*.py`, and a `pyproject.toml` with
  `[tool.pytest.ini_options] pythonpath = ["src"]`.
- Run tests: `python3 -m pytest -q`
- Use type hints and docstrings the way a real team would: on public functions, not
  everywhere.
- Hidden tests: `.maltipoo/key/hidden_tests/test_*.py`. Run them on a copy of the workspace with
  `cp -r .maltipoo/key/hidden_tests/. <copy>/tests/ && cd <copy> && python3 -m pytest -q`.
