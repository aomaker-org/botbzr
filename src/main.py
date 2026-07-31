import argparse
import sys
from .client import BotClient
import requests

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
