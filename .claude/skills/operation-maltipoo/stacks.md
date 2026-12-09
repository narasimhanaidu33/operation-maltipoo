# Supported stacks

Only these three are supported. Each must build and test with one command and no network
access beyond the package manager's first install.

## python

- Python 3.10+, standard library only for the app code.
- Tests: `pytest` (the only dependency, listed in `requirements-dev.txt`).
- Layout: `src/<package>/...`, `tests/test_*.py`, `pyproject.toml` with
  `[tool.pytest.ini_options] pythonpath = ["src"]`.
- Run tests: `python3 -m pytest -q`
- Hidden tests: `.maltipoo/key/hidden_tests/test_*.py`. Run on a copy of the workspace with
  `cp -r .maltipoo/key/hidden_tests/. <copy>/tests/ && cd <copy> && python3 -m pytest -q`.

## java

- Java 17+, Maven, JUnit 5 (`org.junit.jupiter:junit-jupiter`), no other dependencies.
- Layout: standard Maven, `src/main/java/<pkg>/...`, `src/test/java/<pkg>/...Test.java`.
- Run tests: `mvn -q test`
- Hidden tests: `.maltipoo/key/hidden_tests/**/*Test.java`, mirroring the package layout. Run on
  a copy with `cp -r .maltipoo/key/hidden_tests/. <copy>/src/test/java/ && cd <copy> && mvn -q test`.

## cpp

- C++17, CMake 3.16+, any of g++/clang++. No external libraries and no network fetch.
- Tests: a single bundled header `tests/check.hpp` (tiny assert-style framework the generator
  writes: `CHECK(expr)`, `CHECK_EQ(a, b)`, `CHECK_THROWS(expr)`, test registration with
  `TEST_CASE(name)`, a `main` that runs all and returns non-zero on failure). Registered with
  CTest.
- Layout: `include/<proj>/*.hpp`, `src/*.cpp`, `tests/test_*.cpp`, `CMakeLists.txt` that globs
  `tests/test_*.cpp` into one test binary.
- Run tests: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug && cmake --build build && ctest --test-dir build --output-on-failure`
- Build with `-Wall -Wextra`; the baseline must compile without warnings except where a bug
  is intended.
- Hidden tests: `.maltipoo/key/hidden_tests/test_*.cpp`. Run on a copy with
  `cp -r .maltipoo/key/hidden_tests/. <copy>/tests/` then the same build and test command
  (use a fresh `build` directory).
