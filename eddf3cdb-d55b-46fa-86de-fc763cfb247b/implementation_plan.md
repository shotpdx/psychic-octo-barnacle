# Python Hello World CLI Implementation Plan

> **For Tech Lead:** REQUIRED SUB-SKILL: Invoke the `.lakefoundry/skills/techlead/lakefoundry-subagent-development/SKILL.md` skill to implement this plan task-by-task.

**Goal:** Implement a Python CLI application that greets a user by name, with a `main.py` entry point, a `--name` argument, and comprehensive pytest coverage.

**Architecture:** The application will consist of a `main.py` file containing the CLI logic using `argparse` and a `test_main.py` file for unit tests.

**Tech Stack:** Python, `argparse`, `pytest`

---

### Task 1: Create `main.py` and `test_main.py`

**Files:**
- Create: `main.py`
- Create: `test_main.py`

**Step 1: Create empty `main.py`**

```python
# main.py
```

**Step 2: Create empty `test_main.py`**

```python
# test_main.py
```

**Step 3: Commit**

### Task 2: Implement `greet` function and its test

**Files:**
- Modify: `main.py`
- Modify: `test_main.py`

**Step 1: Write the failing test for `greet` function**

```python
# test_main.py
from main import greet

def test_greet_with_name():
    assert greet("World") == "Hello, World!"

def test_greet_without_name():
    assert greet(None) == "Hello, Guest!"
```

**Step 2: Run test to verify it fails**

Run: `pytest test_main.py::test_greet_with_name -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'main'" or "ImportError: cannot import name 'greet' from 'main'"

**Step 3: Write minimal implementation for `greet` function**

```python
# main.py
def greet(name):
    if name:
        return f"Hello, {name}!"
    else:
        return "Hello, Guest!"
```

**Step 4: Run test to verify it passes**

Run: `pytest test_main.py::test_greet_with_name -v`
Expected: PASS

**Step 5: Commit**

### Task 3: Implement CLI argument parsing and its test

**Files:**
- Modify: `main.py`
- Modify: `test_main.py`

**Step 1: Write the failing test for CLI argument parsing**

```python
# test_main.py (add to existing tests)
import subprocess
import sys

def test_cli_with_name():
    result = subprocess.run([sys.executable, "main.py", "--name", "TestUser"], capture_output=True, text=True)
    assert "Hello, TestUser!" in result.stdout

def test_cli_without_name():
    result = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
    assert "Hello, Guest!" in result.stdout

def test_cli_help_message():
    result = subprocess.run([sys.executable, "main.py", "--help"], capture_output=True, text=True)
    assert "usage: main.py" in result.stdout
    assert "--name" in result.stdout
```

**Step 2: Run test to verify it fails**

Run: `pytest test_main.py::test_cli_with_name -v`
Expected: FAIL (main.py will not yet handle arguments correctly)

**Step 3: Write minimal implementation for CLI argument parsing**

```python
# main.py (add to existing code)
import argparse

def main():
    parser = argparse.ArgumentParser(description="A simple greeting CLI.")
    parser.add_argument("--name", type=str, help="The name to greet.")
    args = parser.parse_args()
    print(greet(args.name))

if __name__ == "__main__":
    main()
```

**Step 4: Run test to verify it passes**

Run: `pytest test_main.py::test_cli_with_name -v`
Expected: PASS

**Step 5: Commit**

### Task 4: Verify PEP 8 compliance

**Files:**
- None (analysis only)

**Step 1: Run flake8 to check for PEP 8 compliance**

Run: `flake8 main.py test_main.py`
Expected: No output (no errors)

**Step 2: If errors, fix them and re-run flake8**

**Step 3: Commit**
