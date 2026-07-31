# Bot Client

A simple Python project scaffolded to communicate with an external bot or API via HTTP requests.
It includes a basic client module, a CLI interface to chat with the bot, and unit tests using `pytest` and `responses`.

## Structure

- `src/client.py`: Contains the `BotClient` class for communicating with a bot's API (`/chat`, `/status`).
- `src/main.py`: A command-line script to initiate a chat with the bot interactively.
- `tests/`: Contains unit tests for the client code.

## Requirements

The project dependencies are listed in `requirements.txt`.
You will need:
- `requests`
- `pytest`
- `responses`

## Setup

1. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

You can run the interactive CLI chat by executing:

```bash
python -m src.main --url http://your-bot-api-url.com
```

If you don't provide a `--url`, it will default to `http://localhost:8000`.

Type your message when prompted. Type `quit` or `exit` to end the chat.

## Testing

To run the unit tests, use:

```bash
python -m pytest tests/
```
