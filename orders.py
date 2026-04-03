import logging
from binance.exceptions import BinanceAPIException, BinanceRequestException


logger = logging.getLogger(__name__)


def place_futures_order(client, symbol, side, order_type, quantity, price=None):
    try:
        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': quantity,
        }
        
        if order_type.upper() == 'LIMIT':
            params['price'] = price
            params['timeInForce'] = 'GTC'
        elif order_type.upper() == 'STOP_MARKET':
            params['stopPrice'] = price

        logger.info("Sending order request: %s", params)
        response = client.futures_create_order(**params)
        logger.info("Order response received: %s", response)
        return response

    except BinanceRequestException as e:
        logger.error("Network/request error: %s", e)
        print(f"Network/request error: {e}")
    except BinanceAPIException as e:
        logger.error("Binance API error: %s - %s", e.status_code, e.message)
        print(f"Binance API error: {e.message}")
    except Exception as e:
        logger.exception("Unexpected error while placing order")
        print(f"Unexpected error: {e}")