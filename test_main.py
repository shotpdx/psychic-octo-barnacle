import pytest
from unittest.mock import patch
from io import StringIO
import sys
from main import main

def test_greeting_with_name():
    with patch('sys.stdout', new=StringIO()) as fake_out:
        with patch('sys.argv', ['main.py', '--name', 'TestUser']):
            main()
        assert fake_out.getvalue().strip() == 'Hello, TestUser!'

def test_greeting_without_name():
    with patch('sys.stdout', new=StringIO()) as fake_out:
        with patch('sys.argv', ['main.py']):
            main()
        assert fake_out.getvalue().strip() == 'Hello, World!'

def test_help_message():
    with pytest.raises(SystemExit) as pytest_wrapped_e:
        with patch('sys.stdout', new=StringIO()) as fake_out:
            with patch('sys.stderr', new=StringIO()) as fake_err:
                with patch('sys.argv', ['main.py', '--help']):
                    main()
    assert pytest_wrapped_e.type == SystemExit
    assert pytest_wrapped_e.value.code == 0
    assert 'usage: main.py [-h] [--name NAME]' in fake_out.getvalue()
    assert 'The name to greet.' in fake_out.getvalue()
