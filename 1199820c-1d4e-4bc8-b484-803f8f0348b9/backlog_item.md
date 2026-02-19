# Backlog Item

**Title:** Create a Python hello world CLI

**Description:**
Create a simple Python CLI application that:
1. Has a main.py entry point
2. Accepts a --name argument
3. Prints "Hello, {name}!" when run
4. Includes a pytest test file that verifies the greeting works correctly

**Acceptance Criteria:**
- Running `python main.py --name World` outputs "Hello, World!"
- Running `python main.py` without arguments shows usage help
- pytest tests pass
- Code follows PEP 8 style guidelines

## Pod Context

- **Pod ID**: e2e-test-pod
- **UC Catalog**: test_catalog
- **UC Schema**: test_schema
- **UC Volume**: test_volume

## Working Directory

Files should be created in the current sandbox directory.
