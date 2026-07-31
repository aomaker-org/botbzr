import pytest
from unittest.mock import patch, MagicMock
from src.main import main, ANSI_ESCAPE
import io
import sys

def test_ansi_escape_regex():
    malicious_string = "\x1b[31mRed Text\x1b[0m"
    clean_string = "Red Text"
    assert ANSI_ESCAPE.sub('', malicious_string) == clean_string

    another_malicious = "\033[2J\033[HCleared"
    clean_another = "Cleared"
    assert ANSI_ESCAPE.sub('', another_malicious) == clean_another

@patch('src.main.BotClient')
@patch('builtins.input')
@patch('sys.stdout', new_callable=io.StringIO)
def test_main_sanitizes_output(mock_stdout, mock_input, MockBotClient):
    # Setup mock bot client
    mock_client_instance = MockBotClient.return_value
    mock_client_instance.get_status.return_value = {"status": "online"}
    mock_client_instance.send_message.return_value = {"response": "\x1b[31mMalicious\x1b[0m"}

    # Setup mock input
    mock_input.side_effect = ['hello', 'quit']

    # Run main
    with patch('sys.argv', ['main.py']):
        main()

    output = mock_stdout.getvalue()

    # Check that output contains sanitized string and does NOT contain ANSI codes
    assert "Bot: Malicious" in output
    assert "\x1b[31m" not in output
    assert "\x1b[0m" not in output
