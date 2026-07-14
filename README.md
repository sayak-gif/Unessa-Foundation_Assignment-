# Binance Futures Testnet Trading Bot

A simplified, robust Python CLI trading bot designed to execute MARKET, LIMIT, and STOP_MARKET (Bonus) orders on the Binance Futures Testnet (USDT-M).

## Features
- **Orders**: Place Market, Limit, and Stop Market orders.
- **Support**: Bi-directional trades (BUY/SELL).
- **Architecture**: Modular structure separating the CLI, Validation, Client, and Order logic.
- **Logging**: Rotating file logs (`trading_bot.log`) and Rich console output.
- **Error Handling**: Graceful exception catching for API errors, network issues, and input validation.
- **UX**: Enhanced terminal experience using `Typer` and `Rich`.

## Setup Steps

1. **Clone the repository / Extract the folder.**
2. **Ensure Python 3.8+ is installed.**
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure Environment Variables:**
   - Copy `.env.example` to `.env`.
   - Add your Binance Futures Testnet API Key and Secret to the `.env` file.

## How to Run Examples

Navigate to the project root directory and run the CLI using Python:

**1. Place a MARKET BUY Order:**
```bash
python trading_bot/cli.py BTCUSDT BUY MARKET 0.001
```

**2. Place a LIMIT SELL Order:**
```bash
python trading_bot/cli.py BTCUSDT SELL LIMIT 0.001 --price 65000
```

**3. Place a STOP_MARKET BUY Order (Bonus):**
```bash
python trading_bot/cli.py BTCUSDT BUY STOP_MARKET 0.001 --price 66000
```

## View Logs

All API requests, responses, and errors are logged to `trading_bot.log`. Check this file if an order fails to execute for detailed traceback and Binance API response messages.

## Assumptions
- Standard symbol format (e.g., BTCUSDT).
- Testnet account has sufficient USDT balance to cover margin requirements.
- Uses `python-binance` library which automatically handles secure signature generation.
