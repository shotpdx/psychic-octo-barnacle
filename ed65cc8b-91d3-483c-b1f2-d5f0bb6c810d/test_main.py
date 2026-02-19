import pytest
from unittest.mock import patch
import main # Assuming main.py is in the same directory
import io
import argparse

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