from binance.client import Client
from binance.exceptions import BinanceAPIException
from typing import Dict, Any, Optional
from .logging_config import setup_logger

logger = setup_logger()

def place_order(
    client: Client,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    stop_price: Optional[float] = None
) -> Dict[str, Any]:
    
    logger.info(f"Attempting to place {order_type} {side} order for {quantity} {symbol}...")
    
    order_params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }
    
    if order_type.upper() == "LIMIT":
        order_params["price"] = price
        order_params["timeInForce"] = "GTC" # Good Till Cancelled
    elif order_type.upper() == "STOP_MARKET":
        order_params["stopPrice"] = stop_price if stop_price else price
        
    try:
        logger.debug(f"Sending order to API with params: {order_params}")
        response = client.futures_create_order(**order_params)
        logger.info(f"Order successful! Order ID: {response.get('orderId')}")
        logger.debug(f"Full API Response: {response}")
        return response
    except BinanceAPIException as e:
        logger.error(f"Failed to place order. Binance API Exception: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error placing order: {e}")
        raise
        
def format_order_response(response: Dict[str, Any]) -> str:
    order_id = response.get("orderId", "N/A")
    status = response.get("status", "N/A")
    executed_qty = response.get("executedQty", "0")
    avg_price = response.get("avgPrice", "0")
    
    return (
        f"[bold green]Order Placed Successfully![/bold green]\n"
        f"Order ID: [cyan]{order_id}[/cyan]\n"
        f"Status: [cyan]{status}[/cyan]\n"
        f"Executed Quantity: [cyan]{executed_qty}[/cyan]\n"
        f"Average Price: [cyan]{avg_price}[/cyan]"
    )
