import argparse
import sys
import re
from .client import BotClient
import requests

# ANSI escape sequence regex for sanitization
ANSI_ESCAPE = re.compile(r'(?:\x1B[@-_]|[\x80-\x9F])[0-?]*[ -/]*[@-~]')

def main():
    parser = argparse.ArgumentParser(description="Chat with a bot via its API.")
    parser.add_argument("--url", type=str, default="http://localhost:8000", help="Base URL of the bot API")
    args = parser.parse_args()

    client = BotClient(args.url)

    print(f"Connecting to bot at {args.url}...")
    try:
        status = client.get_status()
        print(f"Bot status: {status}")
    except requests.exceptions.RequestException as e:
        print(f"Failed to connect to the bot: {e}")
        print("Continuing anyway (the bot might not support /status)...")

    print("\n--- Chat Started (type 'quit' or 'exit' to stop) ---")
    while True:
        try:
            user_input = input("You: ")
            if user_input.strip().lower() in ['quit', 'exit']:
                break

            if not user_input.strip():
                continue

            response = client.send_message(user_input)

            # Assuming the bot returns {"response": "..."} or similar
            bot_reply = response.get("response", response)

            # Sanitize the reply to prevent terminal escape sequence injection
            if isinstance(bot_reply, str):
                bot_reply = ANSI_ESCAPE.sub('', bot_reply)

            print(f"Bot: {bot_reply}")

        except requests.exceptions.RequestException as e:
            print(f"Error communicating with the bot: {e}")
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except EOFError:
            print("\nExiting...")
            break

if __name__ == "__main__":
    main()
