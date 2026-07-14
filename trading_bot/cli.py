import typer
from rich.console import Console
from rich.panel import Panel
from typing import Optional
import sys

from bot.client import get_binance_client
from bot.orders import place_order, format_order_response
from bot.validators import validate_side, validate_order_type, validate_quantity, validate_price_for_type
from bot.logging_config import setup_logger

app = typer.Typer(help="Binance Futures Testnet Trading Bot")
console = Console()
logger = setup_logger()

@app.command()
def trade(
    symbol: str = typer.Argument(..., help="Trading symbol (e.g., BTCUSDT)"),
    side: str = typer.Argument(..., help="Trade side: BUY or SELL"),
    order_type: str = typer.Argument(..., help="Order type: MARKET, LIMIT, STOP_MARKET"),
    quantity: float = typer.Argument(..., help="Quantity to trade"),
    price: Optional[float] = typer.Option(None, "--price", "-p", help="Price (required for LIMIT/STOP_MARKET orders)"),
):
    """
    Place an order on the Binance Futures Testnet.
    """
    try:
        # Validate inputs
        symbol = symbol.upper()
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        validate_price_for_type(order_type, price)

        console.print(Panel.fit(
            f"Preparing to place {order_type} {side} order for {quantity} {symbol}" + 
            (f" at price {price}" if price else ""),
            title="Order Request Summary",
            border_style="blue"
        ))

        # Initialize Client
        with console.status("[bold green]Connecting to Binance Testnet...") as status:
            client = get_binance_client()
            
            status.update("[bold green]Sending order to exchange...")
            
            # Place Order
            response = place_order(
                client=client,
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price
            )
            
        # Display Success
        formatted_response = format_order_response(response)
        console.print(Panel(formatted_response, title="Order Response Details", border_style="green"))
        
    except typer.BadParameter as e:
        console.print(f"[bold red]Input Error:[/bold red] {e}")
        sys.exit(1)
    except ValueError as e:
        console.print(f"[bold red]Configuration Error:[/bold red] {e}")
        sys.exit(1)
    except Exception as e:
        console.print(f"[bold red]Order Execution Failed![/bold red]")
        console.print(f"Check trading_bot.log for detailed error information.")
        sys.exit(1)

if __name__ == "__main__":
    app()
