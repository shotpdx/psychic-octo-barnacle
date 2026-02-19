# Create a Python hello world CLI Implementation Plan

> **For Tech Lead:** REQUIRED SUB-SKILL: Invoke the `.lakefoundry/skills/techlead/lakefoundry-subagent-development/SKILL.md` skill to implement this plan task-by-task.

**Goal:** Implement a Python CLI application that greets a user by name, with a test.

**Architecture:** A simple Python CLI using `argparse` for argument parsing and `pytest` for testing.

**Tech Stack:** Python, `argparse`, `pytest`.

---

### Task 1: Create main.py with basic structure and failing test

**Files:**
- Create: `main.py`
- Create: `test_main.py`

**Step 1: Write the failing test for default greeting**

```python
# test_main.py
from main import main

def test_main_default_greeting(capsys):
    main([])
    captured = capsys.readouterr()
    assert "Hello, World!" in captured.out
```

**Step 2: Run test to verify it fails**

Run: `pytest test_main.py::test_main_default_greeting -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'main'"

**Step 3: Write minimal implementation for main.py (default greeting)**

```python
# main.py
import argparse

def main(args=None):
    parser = argparse.ArgumentParser(description="A simple greeting CLI.")
    parser.add_argument("--name", default="World", help="The name to greet.")
    parsed_args = parser.parse_args(args)
    print(f"Hello, {parsed_args.name}!")

if __name__ == "__main__":
    main()
```

**Step 4: Run test to verify it passes**

Run: `pytest test_main.py::test_main_default_greeting -v`
Expected: PASS

**Step 5: Commit**

### Task 2: Implement --name argument and test it

**Files:**
- Modify: `main.py`
- Modify: `test_main.py`

**Step 1: Write the failing test for --name argument**

```python
# test_main.py
from main import main

def test_main_custom_greeting(capsys):
    main(["--name", "Lakefoundry"])
    captured = capsys.readouterr()
    assert "Hello, Lakefoundry!" in captured.out
```

**Step 2: Run test to verify it fails**

Run: `pytest test_main.py::test_main_custom_greeting -v`
Expected: PASS (because the previous implementation already handles this, but we are following TDD strictly)

**Step 3: No implementation needed (already covered)**

**Step 4: Run test to verify it passes**

Run: `pytest test_main.py::test_main_custom_greeting -v`
Expected: PASS

**Step 5: Commit**

### Task 3: Verify usage help message

**Files:**
- Modify: `test_main.py`

**Step 1: Write the failing test for usage help**

```python
# test_main.py
import pytest
from main import main

def test_main_shows_usage_help(capsys):
    with pytest.raises(SystemExit) as e:
        main(["--help"])
    assert e.value.code == 0
    captured = capsys.readouterr()
    assert "usage: main.py [--name NAME]" in captured.out
    assert "A simple greeting CLI." in captured.out
    assert "The name to greet." in captured.out
```

**Step 2: Run test to verify it fails**

Run: `pytest test_main.py::test_main_shows_usage_help -v`
Expected: PASS (argparse handles --help by default)

**Step 3: No implementation needed (already covered by argparse)**

**Step 4: Run test to verify it passes**

Run: `pytest test_main.py::test_main_shows_usage_help -v`
Expected: PASS

**Step 5: Commit**

### Task 4: Run Ruff for PEP 8 compliance

**Files:**
- None

**Step 1: Run Ruff**

Run: `ruff check main.py test_main.py`
Expected: No issues, or fix any reported issues.

**Step 2: Commit**

### Task 5: Final test execution

**Files:**
- None

**Step 1: Run all tests**

Run: `pytest`
Expected: All tests pass.

**Step 2: Commit**
