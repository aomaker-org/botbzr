import pytest
from unittest.mock import patch, MagicMock
import requests
from src.main import main

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
@patch('sys.argv', ['main.py'])
def test_main_default_url_and_quit(mock_input, mock_print, mock_bot_client_class):
    # Simulate user typing 'quit' immediately
    mock_input.return_value = 'quit'

    # Mock the get_status to return something
    mock_client_instance = mock_bot_client_class.return_value
    mock_client_instance.get_status.return_value = 'online'

    main()

    # Verify the client was initialized with the default URL
    mock_bot_client_class.assert_called_once_with('http://localhost:8000')

    # Verify status was checked
    mock_client_instance.get_status.assert_called_once()
    mock_print.assert_any_call("Bot status: online")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
@patch('sys.argv', ['main.py', '--url', 'http://custom-url.com'])
def test_main_custom_url(mock_input, mock_print, mock_bot_client_class):
    # Simulate user typing 'exit'
    mock_input.return_value = 'exit'

    main()

    # Verify the client was initialized with the custom URL
    mock_bot_client_class.assert_called_once_with('http://custom-url.com')

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
@patch('sys.argv', ['main.py'])
def test_main_empty_input_then_quit(mock_input, mock_print, mock_bot_client_class):
    # Simulate empty input, spaces, and then quit
    mock_input.side_effect = ['', '   ', 'quit']

    main()

    mock_client_instance = mock_bot_client_class.return_value
    # send_message should not be called for empty inputs
    mock_client_instance.send_message.assert_not_called()

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
@patch('sys.argv', ['main.py'])
def test_main_chat_interaction(mock_input, mock_print, mock_bot_client_class):
    # Simulate sending a message and then quitting
    mock_input.side_effect = ['hello', 'quit']
    mock_client_instance = mock_bot_client_class.return_value
    mock_client_instance.send_message.return_value = {"response": "hi there"}

    main()

    # Verify send_message was called with the user input
    mock_client_instance.send_message.assert_called_once_with('hello')

    # Verify the bot's response was printed
    mock_print.assert_any_call("Bot: hi there")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
@patch('sys.argv', ['main.py'])
def test_main_chat_interaction_no_response_key(mock_input, mock_print, mock_bot_client_class):
    # Simulate sending a message and then quitting
    mock_input.side_effect = ['hello', 'quit']
    mock_client_instance = mock_bot_client_class.return_value
    # If the response doesn't have "response" key but it's a dict
    mock_client_instance.send_message.return_value = {"message": "hi"}

    main()

    # Verify the whole dict is used if "response" key is missing
    mock_print.assert_any_call("Bot: {'message': 'hi'}")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
@patch('sys.argv', ['main.py'])
def test_main_get_status_request_exception(mock_input, mock_print, mock_bot_client_class):
    mock_input.return_value = 'quit'
    mock_client_instance = mock_bot_client_class.return_value
    # Simulate RequestException during status check
    mock_client_instance.get_status.side_effect = requests.exceptions.RequestException("Connection error")

    main()

    # Verify appropriate error message was printed
    mock_print.assert_any_call("Failed to connect to the bot: Connection error")
    mock_print.assert_any_call("Continuing anyway (the bot might not support /status)...")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
@patch('sys.argv', ['main.py'])
def test_main_send_message_request_exception(mock_input, mock_print, mock_bot_client_class):
    mock_input.side_effect = ['hello', 'quit']
    mock_client_instance = mock_bot_client_class.return_value
    # Simulate RequestException during send_message
    mock_client_instance.send_message.side_effect = requests.exceptions.RequestException("Timeout")

    main()

    # Verify appropriate error message was printed
    mock_print.assert_any_call("Error communicating with the bot: Timeout")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
@patch('sys.argv', ['main.py'])
def test_main_keyboard_interrupt(mock_input, mock_print, mock_bot_client_class):
    # Simulate KeyboardInterrupt on input
    mock_input.side_effect = KeyboardInterrupt()

    main()

    # Verify exit message
    mock_print.assert_any_call("\nExiting...")

@patch('src.main.BotClient')
@patch('builtins.print')
@patch('builtins.input')
@patch('sys.argv', ['main.py'])
def test_main_eof_error(mock_input, mock_print, mock_bot_client_class):
    # Simulate EOFError on input
    mock_input.side_effect = EOFError()

    main()

    # Verify exit message
    mock_print.assert_any_call("\nExiting...")
