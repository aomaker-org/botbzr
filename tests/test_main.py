import pytest
from unittest.mock import patch, MagicMock
import requests
from src.main import main
import sys

def test_main_connection_failure(capsys):
    with patch('sys.argv', ['main.py', '--url', 'http://fake-url.com']):
        with patch('src.main.BotClient') as MockClient:
            mock_client_instance = MockClient.return_value
            mock_client_instance.get_status.side_effect = requests.exceptions.RequestException("Connection refused")

            with patch('builtins.input', side_effect=EOFError):
                main()

    captured = capsys.readouterr()
    assert "Failed to connect to the bot: Connection refused" in captured.out
    assert "Continuing anyway (the bot might not support /status)..." in captured.out
