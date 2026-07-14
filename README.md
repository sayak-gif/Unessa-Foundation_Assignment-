# Binance Futures Testnet Trading Bot

A Python command-line trading bot for placing futures orders on the Binance USDT-M Testnet. The project is designed as a small, modular CLI application with input validation, structured logging, and clear separation between exchange access, order execution, and user interaction.

## Overview

This project allows you to submit testnet futures orders from the terminal using a simple CLI built with `Typer` and `Rich`. It supports common order flows and is structured to stay readable, easy to extend, and safe to run in a sandboxed test environment.

## Features

- Place `MARKET`, `LIMIT`, and `STOP_MARKET` orders on the Binance Futures Testnet
- Support both `BUY` and `SELL` order directions
- Validate trading inputs before sending requests to the exchange
- Display clean terminal output with Rich panels and status messages
- Log requests, responses, and failures to a rotating log file
- Keep exchange client setup, order logic, logging, and validation in separate modules

## Tech Stack

- Python
- `python-binance`
- `Typer`
- `Rich`
- `python-dotenv`

## Project Structure

```text
Binance Futures Testnet/
|-- trading_bot/
|   |-- cli.py
|   `-- bot/
|       |-- __init__.py
|       |-- client.py
|       |-- logging_config.py
|       |-- orders.py
|       `-- validators.py
|-- .env.example
|-- .gitignore
|-- README.md
`-- requirements.txt
```

## Prerequisites

Before running the project, make sure you have:

- Python 3.8 or newer
- A Binance Futures Testnet account
- Binance Testnet API credentials

## Installation

1. Clone the repository:

```bash
git clone https://github.com/sayak-gif/Unessa-Foundation_Assignment-.git
cd Unessa-Foundation_Assignment-
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Setup

Create a `.env` file in the project root by copying `.env.example` and adding your Binance Futures Testnet credentials.

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

Required variables:

| Variable | Description |
| --- | --- |
| `BINANCE_API_KEY` | Binance Futures Testnet API key |
| `BINANCE_API_SECRET` | Binance Futures Testnet API secret |

## Usage

Run the CLI from the project root:

```bash
python trading_bot/cli.py [SYMBOL] [SIDE] [ORDER_TYPE] [QUANTITY] [OPTIONS]
```

Arguments:

| Argument | Description | Example |
| --- | --- | --- |
| `SYMBOL` | Futures symbol | `BTCUSDT` |
| `SIDE` | Trade direction | `BUY` or `SELL` |
| `ORDER_TYPE` | Order type | `MARKET`, `LIMIT`, `STOP_MARKET` |
| `QUANTITY` | Order quantity | `0.001` |

Options:

| Option | Description |
| --- | --- |
| `--price`, `-p` | Required for `LIMIT` and `STOP_MARKET` orders |

## Examples

Place a market buy order:

```bash
python trading_bot/cli.py BTCUSDT BUY MARKET 0.001
```

Place a limit sell order:

```bash
python trading_bot/cli.py BTCUSDT SELL LIMIT 0.001 --price 65000
```

Place a stop market buy order:

```bash
python trading_bot/cli.py BTCUSDT BUY STOP_MARKET 0.001 --price 66000
```

## Logging

The application writes detailed logs to:

```text
trading_bot.log
```

Logging behavior:

- Console output is optimized for readability with `Rich`
- File logging captures debug-level details
- Log rotation is enabled to prevent unlimited growth

## Validation and Error Handling

The bot validates:

- Order side must be `BUY` or `SELL`
- Order type must be `MARKET`, `LIMIT`, or `STOP_MARKET`
- Quantity must be greater than zero
- Price must be provided and valid for `LIMIT` and `STOP_MARKET` orders

If something fails, the CLI prints a user-friendly message and detailed information is preserved in the log file.

## Architecture Notes

The codebase is intentionally split into focused modules:

- `cli.py` handles command-line interaction and presentation
- `client.py` loads environment variables and creates the Binance testnet client
- `orders.py` builds and submits orders, then formats responses
- `validators.py` performs input validation
- `logging_config.py` configures console and file logging

## Safety Note

This project targets the Binance Futures Testnet endpoint, not live trading. Even so, keep your API credentials private and never commit your real `.env` file to source control.

## Future Improvements

- Add automated tests for validators and order formatting
- Support additional order parameters such as leverage or reduce-only
- Add symbol precision checks before order placement
- Package the CLI for simpler installation and execution

## License

This project is provided for educational and assignment purposes.
