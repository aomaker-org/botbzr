import pytest
from unittest.mock import patch, MagicMock
import sys
from src.main import main

def test_main_empty_input(capsys):
    """
    Test that when the user enters an empty string, the main loop continues
    and does not send a message to the bot.
    """
    # Mock sys.argv to prevent argparse from exiting or requiring actual args
    test_args = ["main.py", "--url", "http://fake-bot-url.com"]

    # We will simulate the user inputting:
    # 1. An empty string ""
    # 2. A string with only spaces "   "
    # 3. "quit" to exit the loop
    inputs = ["", "   ", "quit"]

    # We need to mock:
    # 1. BotClient to avoid actual network requests and track send_message calls
    # 2. builtins.input to provide our simulated inputs

    with patch("sys.argv", test_args), \
         patch("src.main.BotClient") as MockClient, \
         patch("builtins.input", side_effect=inputs):

        # Setup the mock client
        mock_instance = MockClient.return_value
        mock_instance.get_status.return_value = {"status": "online"}

        # Run the main function
        main()

        # Assertions
        # 1. The client should have been instantiated
        MockClient.assert_called_once_with("http://fake-bot-url.com")

        # 2. get_status should have been called
        mock_instance.get_status.assert_called_once()

        # 3. send_message should NOT have been called, because empty inputs are skipped
        mock_instance.send_message.assert_not_called()

        # 4. Verify output if needed (optional, just ensuring the loop didn't break incorrectly)
        captured = capsys.readouterr()
        assert "Chat Started" in captured.out
        assert "Exiting..." not in captured.out # It doesn't print "Exiting..." on normal break, only on KeyboardInterrupt/EOFError
