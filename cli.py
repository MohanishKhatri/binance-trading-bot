import argparse
import logging
import os
import sys
from client import get_futures_client
from orders import place_futures_order
from validators import validate_order_input

logging.basicConfig(
    filename='bot_activity.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def _use_color():
    return sys.stdout.isatty() and os.getenv("NO_COLOR") is None


def _style(text, color=None, bold=False):
    if not _use_color():
        return text

    parts = []
    if bold:
        parts.append("1")
    if color == "cyan":
        parts.append("36")
    elif color == "green":
        parts.append("32")
    elif color == "yellow":
        parts.append("33")
    elif color == "red":
        parts.append("31")

    if not parts:
        return text

    return f"\033[{';'.join(parts)}m{text}\033[0m"


def print_section(title):
    border = "=" * 42
    print()
    print(_style(border, color="cyan", bold=True))
    print(_style(f"{title:^42}", color="cyan", bold=True))
    print(_style(border, color="cyan", bold=True))


def print_field(label, value):
    print(f"  {label:<14} {value}")


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet order placement tool")
    parser.add_argument("--symbol", required=True, type=str.upper, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, type=str.upper, choices=['BUY', 'SELL'])
    parser.add_argument("--type", required=True, type=str.upper, choices=['MARKET', 'LIMIT', 'STOP_MARKET'])
    parser.add_argument("--qty", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price (required for LIMIT, used as trigger for STOP_MARKET)")
    

    args = parser.parse_args()

    is_valid, error_msg = validate_order_input(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.qty,
        price=args.price,
    )
    if not is_valid:
        print(_style(f"Validation error: {error_msg}", color="red", bold=True))
        return

    print_section("ORDER REQUEST")
    print_field("Symbol", args.symbol)
    print_field("Side", args.side)
    print_field("Type", args.type)
    print_field("Quantity", args.qty)
    if args.type == 'LIMIT':
        print_field("Price", args.price)
    elif args.type == 'STOP_MARKET':
        print_field("Trigger", args.price)

    client = get_futures_client()
    result = place_futures_order(client, args.symbol, args.side, args.type, args.qty, args.price)

    is_success = result and ('orderId' in result or 'algoId' in result)

    if is_success:
        print()
        print(_style("[SUCCESS] Order submitted successfully.", color="green", bold=True))
        print_section("ORDER RESPONSE")
        print_field("Order ID", result.get('orderId', result.get('algoId')))
        print_field("Status", result.get('status', result.get('algoStatus', 'N/A')))
        print_field("Executed Qty", result.get('executedQty', result.get('cumQty', '0')))
        print_field("Avg Price", result.get('avgPrice', result.get('price', 'N/A')))
        if result.get('triggerPrice') is not None:
            print_field("Trigger", result.get('triggerPrice'))
    else:
        print()
        print(_style("[FAILED] Order submission failed. See bot_activity.log for error details.", color="yellow", bold=True))

if __name__ == "__main__":
    main()