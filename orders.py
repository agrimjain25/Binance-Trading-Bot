from client import client
import logging
def place_market_order(symbol, side, qty):
    logging.info(f"Placing MARKET order {side} {symbol} qty={qty}")
    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=qty
    )
    logging.info(f"Order response: {order}")
    return order
def place_limit_order(symbol, side, qty, price):
    logging.info(f"Placing LIMIT order {side} {symbol} qty={qty} price={price}")
    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=qty,
        price=price,
        timeInForce="GTC"
    )
    logging.info(f"Order response: {order}")
    return order