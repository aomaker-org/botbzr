import pytest
import requests
from unittest.mock import patch
from src.main import main

def test_chat_communication_failure(capsys):
    with patch('src.main.BotClient') as MockClient:
        mock_instance = MockClient.return_value
        mock_instance.get_status.return_value = {"status": "online"}
        mock_instance.send_message.side_effect = requests.exceptions.RequestException("Mocked connection error")

        with patch('builtins.input', side_effect=['hello', 'quit']):
            with patch('sys.argv', ['main.py']):
                main()

        captured = capsys.readouterr()
        assert "Error communicating with the bot: Mocked connection error" in captured.out
