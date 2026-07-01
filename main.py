from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.cli import parse_arguments
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)


def main():

    args = parse_arguments()

    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    quantity = validate_quantity(args.quantity)
    price = validate_price(args.price)

    client = BinanceClient()
    manager = OrderManager(client)

    try:

        if order_type == "MARKET":

            response = manager.place_market_order(
                args.symbol,
                side,
                quantity,
            )

        else:

            if price is None:
                raise ValueError("LIMIT order requires --price")

            response = manager.place_limit_order(
                args.symbol,
                side,
                quantity,
                price,
            )

        print("\n" + "=" * 50)
        print("           BINANCE TRADING BOT")
        print("=" * 50)

        print("\n✓ Order placed successfully!\n")

        print(f"Order ID   : {response['orderId']}")
        print(f"Symbol     : {response['symbol']}")
        print(f"Side       : {response['side']}")
        print(f"Type       : {response['type']}")
        print(f"Quantity   : {response['origQty']}")
        print(f"Price      : {response['price']}")
        print(f"Status     : {response['status']}")

        print("\n" + "=" * 50)

    except Exception as e:

        print("\n" + "=" * 50)
        print("            ORDER FAILED")
        print("=" * 50)
        print(e)
        print("=" * 50)


if __name__ == "__main__":
    main()