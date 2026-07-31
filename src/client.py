import requests

class BotClient:
    """
    A simple client to communicate with a bot or API.
    """
    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.timeout = timeout

    def send_message(self, message: str) -> dict:
        """
        Send a message to the bot and get a response.

        Args:
            message: The text message to send to the bot.

        Returns:
            A dictionary containing the bot's response.
        """
        payload = {"message": message}
        response = self.session.post(f"{self.base_url}/chat", json=payload, timeout=self.timeout)
        response.raise_for_status()
        return response.json()

    def get_status(self) -> dict:
        """
        Get the status of the bot.

        Returns:
            A dictionary containing the bot's status.
        """
        response = self.session.get(f"{self.base_url}/status", timeout=self.timeout)
        response.raise_for_status()
        return response.json()
