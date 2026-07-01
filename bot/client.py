import os
import requests
from dotenv import load_dotenv

from bot.auth import get_timestamp, generate_signature
from bot.config import API_KEY, API_SECRET, BASE_URL
load_dotenv()


class BinanceClient:
    def __init__(self):
        self.api_key = API_KEY
        self.secret_key = API_SECRET
        self.base_url = BASE_URL
        if not self.api_key or not self.secret_key:
            raise ValueError("API credentials not found in .env")

        self.headers = {
            "X-MBX-APIKEY": self.api_key
        }

    def send_request(self, method, endpoint, params=None):

        if params is None:
            params = {}

        params["timestamp"] = get_timestamp()

        signature = generate_signature(
            self.secret_key,
            params
        )

        params["signature"] = signature

        url = f"{self.base_url}{endpoint}"

        response = requests.request(
            method=method,
            url=url,
            headers=self.headers,
            params=params,
            timeout=10,
        )

        try:
            response.raise_for_status()

        except requests.exceptions.HTTPError:
            try:
                error = response.json()
                raise Exception(
                    f"Binance Error {error.get('code')}: {error.get('msg')}"
                )
            except ValueError:
                raise Exception(response.text)

        return response.json()