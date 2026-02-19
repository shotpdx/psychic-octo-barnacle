# Create a Python hello world CLI Implementation Plan

> **For Tech Lead:** REQUIRED SUB-SKILL: Invoke the `lakefoundry-subagent-development` skill to implement this plan task-by-task.

**Goal:** Implement a simple Python CLI application that prints a personalized "Hello, {name}!" greeting, including a pytest test suite.

**Architecture:** A single `main.py` file will contain the CLI logic using `argparse`. A `test_main.py` file will house the pytest tests to verify functionality.

**Tech Stack:** Python, `argparse` for CLI, `pytest` for testing.

---

### Task 1: Setup project structure and initial test file

**Files:**
- Create: `main.py`
- Create: `test_main.py`

**Step 1: Create an empty `main.py` file**

```python
# main.py
```

**Step 2: Create an empty `test_main.py` file**

```python
# test_main.py
```

**Step 3: Commit**

### Task 2: Write failing test for basic greeting

**Files:**
- Modify: `test_main.py`

**Step 1: Write the failing test for the basic greeting**

```python
# test_main.py
import pytest
from unittest.mock import patch
from main import main # This will fail initially

def test_hello_world_greeting():
    with patch('sys.argv', ['main.py', '--name', 'World']):
        with patch('builtins.print') as mock_print:
            main()
            mock_print.assert_called_once_with("Hello, World!")
```

**Step 2: Run test to verify it fails**

Run: `pytest test_main.py::test_hello_world_greeting -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'main'` or `ImportError: cannot import name 'main' from 'main'`

**Step 3: Commit**

### Task 3: Implement minimal CLI for basic greeting

**Files:**
- Modify: `main.py`

**Step 1: Write minimal implementation to make the basic greeting test pass**

```python
# main.py
import argparse

def main():
    parser = argparse.ArgumentParser(description="A simple hello world CLI.")
    parser.add_argument("--name", type=str, default="World", help="The name to greet.")
    args = parser.parse_args()
    print(f"Hello, {args.name}!")

if __name__ == "__main__":
    main()
```

**Step 2: Run test to verify it passes**

Run: `pytest test_main.py::test_hello_world_greeting -v`
Expected: PASS

**Step 3: Commit**

### Task 4: Write failing test for default greeting

**Files:**
- Modify: `test_main.py`

**Step 1: Write the failing test for the default greeting (no --name argument)**

```python
# test_main.py
import pytest
from unittest.mock import patch
from main import main

def test_hello_default_greeting():
    with patch('sys.argv', ['main.py']):
        with patch('builtins.print') as mock_print:
            main()
            mock_print.assert_called_once_with("Hello, World!")
```

**Step 2: Run test to verify it passes**

Run: `pytest test_main.py::test_hello_default_greeting -v`
Expected: PASS (This test should pass with the current implementation, as the default is already "World")

**Step 3: Commit**

### Task 5: Write failing test for help message

**Files:**
- Modify: `test_main.py`

**Step 1: Write the failing test for the help message (no arguments)**

```python
# test_main.py
import pytest
from unittest.mock import patch
import sys
from main import main

def test_help_message_on_no_args():
    with patch('sys.argv', ['main.py', '--help']):
        with pytest.raises(SystemExit) as pytest_wrapped_e:
            main()
        assert pytest_wrapped_e.type == SystemExit
        assert pytest_wrapped_e.value.code == 0
    # Further checks for output can be added if needed, but SystemExit is key
```

**Step 2: Run test to verify it passes**

Run: `pytest test_main.py::test_help_message_on_no_args -v`
Expected: PASS (This test should pass with the current implementation, as argparse handles --help automatically)

**Step 3: Commit**

### Task 6: Verify CLI behavior manually

**Files:**
- `main.py`

**Step 1: Run the CLI with a name**

Run: `python main.py --name Alice`
Expected: `Hello, Alice!`

**Step 2: Run the CLI without a name**

Run: `python main.py`
Expected: `Hello, World!`

**Step 3: Run the CLI with help argument**

Run: `python main.py --help`
Expected: Usage help message including `--name` argument.

**Step 4: Commit**
