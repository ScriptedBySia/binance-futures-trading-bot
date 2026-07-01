from bot.logging_config import logger


class OrderManager:

    def __init__(self, client):
        self.client = client

    def place_market_order(self, symbol, side, quantity):

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": "MARKET",
            "quantity": quantity,
        }

        logger.info(f"MARKET ORDER -> {params}")

        response = self.client.send_request(
            method="POST",
            endpoint="/fapi/v1/order",
            params=params,
        )

        logger.info(f"Response -> {response}")

        return response

    def place_limit_order(self, symbol, side, quantity, price):

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": "LIMIT",
            "quantity": quantity,
            "price": price,
            "timeInForce": "GTC",
        }

        logger.info(f"LIMIT ORDER -> {params}")

        response = self.client.send_request(
            method="POST",
            endpoint="/fapi/v1/order",
            params=params,
        )

        logger.info(f"Response -> {response}")

        return response