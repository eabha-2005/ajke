# Python Learning Playground (Python 3.11)

[![CI](https://github.com/OWNER/REPO/actions/workflows/python-ci.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/python-ci.yml)

A minimal Python learning playground using Python 3.11, `pytest`, and GitHub Actions CI. It includes a simple app module, tests, and beginner-friendly exercises.

## Requirements
- Python 3.11
- pip

## Setup

Create and activate a virtual environment, then install dependencies.

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Running tests

```bash
pytest -q -rA
```

- The "hello" tests should pass immediately.
- Exercise tests are intentionally failing at first; fix the TODOs to make them pass.

Run only the exercise tests for Exercise 01:

```bash
pytest -q -k exercise_01 -rA
```

## Project structure

```
.
├── .github/workflows/python-ci.yml    # GitHub Actions workflow
├── exercises/
│   └── 01_basics/
│       ├── README.md                  # Instructions and TODO list
│       └── task.py                    # TODO functions to implement
├── src/
│   └── app/
│       ├── __init__.py
│       └── hello.py                   # greet(name) -> "Hello, {name}!"
├── tests/
│   ├── conftest.py                    # Adds src/ to sys.path for imports
│   ├── test_hello.py                  # Verifies greet("World")
│   └── test_exercise_01.py            # Failing tests guiding the exercise
├── requirements.txt                   # pytest>=7
└── README.md
```

## GitHub Actions CI

CI runs on pushes and pull requests targeting `main`.

- Workflow file: `.github/workflows/python-ci.yml`
- It checks out the code, sets up Python 3.11, caches pip, installs dependencies, and runs `pytest` with a summary.

You can view the workflow runs in the Actions tab:

- Relative link: `../../actions/workflows/python-ci.yml`
- Badge (replace OWNER/REPO with your GitHub org/repo):

  ```markdown
  [![CI](https://github.com/OWNER/REPO/actions/workflows/python-ci.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/python-ci.yml)
  ```

## Learning path

- Start with `exercises/01_basics/README.md` and implement functions in `task.py`.
- Re-run tests until they pass. When all tests pass locally, you’re done with Exercise 01.

Happy learning!
