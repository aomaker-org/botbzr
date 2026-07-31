import pytest
from unittest.mock import patch, MagicMock
import requests
import sys

from src.main import main

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
def test_main_default_url_and_quit(mock_input, mock_print, mock_bot_client):
    mock_input.return_value = 'quit'

    mock_client_instance = mock_bot_client.return_value
    mock_client_instance.get_status.return_value = "online"

    with patch.object(sys, 'argv', ['main.py']):
        main()

    mock_bot_client.assert_called_once_with("http://localhost:8000")
    mock_client_instance.get_status.assert_called_once()
    mock_print.assert_any_call("Bot status: online")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
def test_main_custom_url_and_exit(mock_input, mock_print, mock_bot_client):
    mock_input.side_effect = ['exit']

    mock_client_instance = mock_bot_client.return_value
    mock_client_instance.get_status.return_value = "online"

    with patch.object(sys, 'argv', ['main.py', '--url', 'http://custom-url.com']):
        main()

    mock_bot_client.assert_called_once_with("http://custom-url.com")
    mock_client_instance.get_status.assert_called_once()
    mock_print.assert_any_call("Bot status: online")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
def test_main_status_error(mock_input, mock_print, mock_bot_client):
    mock_input.return_value = 'quit'

    mock_client_instance = mock_bot_client.return_value
    mock_client_instance.get_status.side_effect = requests.exceptions.RequestException("Status error")

    with patch.object(sys, 'argv', ['main.py']):
        main()

    mock_client_instance.get_status.assert_called_once()
    mock_print.assert_any_call("Failed to connect to the bot: Status error")
    mock_print.assert_any_call("Continuing anyway (the bot might not support /status)...")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
def test_main_chat_loop(mock_input, mock_print, mock_bot_client):
    mock_input.side_effect = ['Hello', '  ', 'quit']

    mock_client_instance = mock_bot_client.return_value
    mock_client_instance.get_status.return_value = "online"
    mock_client_instance.send_message.return_value = {"response": "Hi there!"}

    with patch.object(sys, 'argv', ['main.py']):
        main()

    mock_client_instance.send_message.assert_called_once_with('Hello')
    mock_print.assert_any_call("Bot: Hi there!")
    assert mock_client_instance.send_message.call_count == 1

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
def test_main_chat_fallback_response(mock_input, mock_print, mock_bot_client):
    mock_input.side_effect = ['Hello', 'quit']

    mock_client_instance = mock_bot_client.return_value
    mock_client_instance.get_status.return_value = "online"
    mock_client_instance.send_message.return_value = {"other": "data"}

    with patch.object(sys, 'argv', ['main.py']):
        main()

    mock_client_instance.send_message.assert_called_once_with('Hello')
    mock_print.assert_any_call("Bot: {'other': 'data'}")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
def test_main_chat_error(mock_input, mock_print, mock_bot_client):
    mock_input.side_effect = ['Hello', 'quit']

    mock_client_instance = mock_bot_client.return_value
    mock_client_instance.get_status.return_value = "online"
    mock_client_instance.send_message.side_effect = requests.exceptions.RequestException("Chat error")

    with patch.object(sys, 'argv', ['main.py']):
        main()

    mock_client_instance.send_message.assert_called_once_with('Hello')
    mock_print.assert_any_call("Error communicating with the bot: Chat error")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
def test_main_keyboard_interrupt(mock_input, mock_print, mock_bot_client):
    mock_input.side_effect = KeyboardInterrupt

    mock_client_instance = mock_bot_client.return_value
    mock_client_instance.get_status.return_value = "online"

    with patch.object(sys, 'argv', ['main.py']):
        main()

    mock_print.assert_any_call("\nExiting...")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
def test_main_eof_error(mock_input, mock_print, mock_bot_client):
    mock_input.side_effect = EOFError

    mock_client_instance = mock_bot_client.return_value
    mock_client_instance.get_status.return_value = "online"

    with patch.object(sys, 'argv', ['main.py']):
        main()

    mock_print.assert_any_call("\nExiting...")
