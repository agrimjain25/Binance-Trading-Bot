import loggerConfig
import argparse
import logging
from orders import place_market_order, place_limit_order
parser = argparse.ArgumentParser()
parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--qty", required=True, type=float)
parser.add_argument("--price", type=float)
args = parser.parse_args()
try:
    if args.type.upper() == "MARKET":
        order = place_market_order(
            args.symbol,
            args.side.upper(),
            args.qty
        )
    elif args.type.upper() == "LIMIT":

        order = place_limit_order(
            args.symbol,
            args.side.upper(),
            args.qty,
            args.price
        )
    print("Order ID:", order["orderId"])
    print("Symbol:", order["symbol"])
    print("Status:", order["status"])
    print("Executed Qty:", order["executedQty"])
    print("Avg Price:", order["avgPrice"])
except Exception as e:
    logging.error(f"Error occurred: {e}")
    print("Something went wrong. Check trade.log for details.")