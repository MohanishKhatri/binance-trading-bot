# Binance Futures Testnet Trading Bot

Python CLI application for placing USDT-M Futures orders on Binance Testnet.

## Scope

- Supported order types: MARKET, LIMIT, STOP_MARKET
- Supported sides: BUY, SELL
- Input validation at CLI level
- Structured modules: client, orders, validators, CLI
- Request/response/error logging to `bot_activity.log`

## Project Files

- `cli.py`: CLI entry point and output formatting
- `client.py`: Binance client setup for testnet
- `orders.py`: order request creation and API call handling
- `validators.py`: input validation rules

## Requirements

- Python 3.x
- Binance Futures Testnet account
- Testnet API credentials

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

## Usage

MARKET:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.002
```

LIMIT:

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --qty 0.002 --price 55000
```

STOP_MARKET (trigger price passed via `--price`):

```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --qty 0.002 --price 60000
```

## Output

The CLI prints:

- Order request summary
- Order response details (`orderId` or `algoId`, status, executed quantity, average price)
- Success or failure message

## Logging

- Logs are written to `bot_activity.log`
- Included logs contain successful MARKET and LIMIT submissions
