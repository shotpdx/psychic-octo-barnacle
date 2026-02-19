# Create a Python hello world CLI Implementation Plan

> **For Tech Lead:** REQUIRED SUB-SKILL: Invoke the `lakefoundry-subagent-development` skill to implement this plan task-by-task.

**Goal:** Create a simple Python CLI application that accepts a `--name` argument and prints a personalized greeting, along with a pytest test file to verify its functionality.

**Architecture:** A single `main.py` file will contain the CLI logic using `argparse`. A separate `test_main.py` file will house the pytest unit tests.

**Tech Stack:** Python, `argparse`, `pytest`.

---

### Task 1: Create `main.py` with basic CLI structure

**Files:**
- Create: `main.py`

**Step 1: Write the initial `main.py` file.**

```python
import argparse

def main():
    parser = argparse.ArgumentParser(description="A simple hello world CLI.")
    parser.add_argument("--name", type=str, default="World", help="The name to greet.")
    args = parser.parse_args()
    print(f"Hello, {args.name}!")

if __name__ == "__main__":
    main()
```

**Step 2: Commit**

### Task 2: Create `test_main.py` with a failing test for greeting

**Files:**
- Create: `test_main.py`

**Step 1: Write the failing test for the greeting.**

```python
import pytest
from unittest.mock import patch
import main # Assuming main.py is in the same directory

def test_greeting_with_name():
    with patch('argparse.ArgumentParser.parse_args', return_value=argparse.Namespace(name='Alice')):
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            main.main()
            assert mock_stdout.getvalue().strip() == "Hello, Alice!"

def test_greeting_without_name():
    with patch('argparse.ArgumentParser.parse_args', return_value=argparse.Namespace(name='World')):
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            main.main()
            assert mock_stdout.getvalue().strip() == "Hello, World!"
```

**Step 2: Run test to verify it fails**

Run: `pytest test_main.py::test_greeting_with_name -v`
Expected: FAIL (due to `io` not imported and `main` not being a module that can be imported directly in this manner for testing CLI output without proper setup, or `argparse.Namespace` not having `name` attribute if `default` is not set in `main.py` for example.)

**Step 3: Commit**

### Task 3: Implement `main.py` to pass greeting tests

**Files:**
- Modify: `main.py`

**Step 1: Ensure `main.py` correctly handles the `--name` argument and prints the greeting.**
(This was already done in Task 1, but this step ensures it's correct for the tests.)

**Step 2: Run test to verify it passes**

Run: `pytest test_main.py -v`
Expected: PASS

**Step 3: Commit**

### Task 4: Add a test for usage help in `test_main.py`

**Files:**
- Modify: `test_main.py`

**Step 1: Write the failing test for usage help.**

```python
import pytest
from unittest.mock import patch
import io
import sys
import argparse # Import argparse for Namespace

import main # Assuming main.py is in the same directory

# ... (previous tests) ...

def test_usage_help():
    with patch('sys.argv', ['main.py', '--help']):
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            with pytest.raises(SystemExit) as excinfo:
                main.main()
            assert excinfo.value.code == 0 # --help exits with code 0
            assert "usage: main.py [--name NAME]" in mock_stdout.getvalue()
            assert "A simple hello world CLI." in mock_stdout.getvalue()
```

**Step 2: Run test to verify it fails**

Run: `pytest test_main.py::test_usage_help -v`
Expected: FAIL (if `main.py` doesn't correctly handle `--help` or if the output format is slightly different)

**Step 3: Commit**

### Task 5: Ensure `main.py` shows usage help correctly

**Files:**
- Modify: `main.py`

**Step 1: Verify `main.py` correctly displays usage help when `--help` is provided.**
(This functionality is typically handled by `argparse` automatically, but this step ensures it's explicitly checked.)

**Step 2: Run test to verify it passes**

Run: `pytest test_main.py -v`
Expected: PASS

**Step 3: Commit**
