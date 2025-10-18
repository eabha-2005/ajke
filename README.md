Beginner-friendly Python Starter (Python 3.11 + pytest)

This repository is a minimal Python starter using Python 3.11, virtual environments, and pytest. It includes a tiny example function in src/hello.py and a unit test in tests/test_hello.py.

What you get
- Python-focused .gitignore
- Minimal dependencies (pytest only)
- src/hello.py with a greet(name) function
- tests/test_hello.py with a simple assertion
- GitHub Actions CI to run tests on pushes and PRs to main

1) Install Python 3.11
- Windows: Download and install from https://www.python.org/downloads/windows/. Check "Add Python to PATH" during installation. Alternatively, use the Microsoft Store or winget: winget install Python.Python.3.11
- macOS: If you use Homebrew: brew install python@3.11. Or download the installer from https://www.python.org/downloads/macos/
- Linux: Use your package manager (e.g., Ubuntu: sudo apt update && sudo apt install -y python3.11 python3.11-venv) or install from https://www.python.org/downloads/

2) Create and activate a virtual environment
Choose one method per OS/shell:
- Windows (PowerShell)
  - py -3.11 -m venv .venv
  - .\.venv\Scripts\Activate.ps1
- Windows (cmd)
  - py -3.11 -m venv .venv
  - .\.venv\Scripts\activate.bat
- macOS/Linux
  - python3.11 -m venv .venv
  - source .venv/bin/activate

3) Install dependencies
- pip install -r requirements.txt

4) Run tests
- pytest -q

5) Edit code and re-run tests
- Open src/hello.py and change the greet function if you like.
- Re-run the tests with pytest -q.

6) Commit, push, and open a PR
- Create a new branch (recommended):
  - git checkout -b my-feature
- Stage and commit your changes:
  - git add -A
  - git commit -m "Implement greet"
- Push your branch and open a Pull Request to main:
  - git push -u origin my-feature
  - Open a PR on GitHub targeting the main branch.

Notes
- CI runs on GitHub Actions for pushes and PRs to main. It installs dependencies from requirements.txt and runs pytest.
- If your system has multiple Python versions, ensure you're using Python 3.11 inside your virtual environment.
