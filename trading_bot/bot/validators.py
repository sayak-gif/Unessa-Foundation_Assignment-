import typer
from typing import Optional

def validate_side(side: str) -> str:
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise typer.BadParameter("Side must be either BUY or SELL.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT", "STOP_MARKET"]:
        raise typer.BadParameter("Order type must be MARKET, LIMIT, or STOP_MARKET.")
    return order_type

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise typer.BadParameter("Quantity must be greater than zero.")
    return quantity

def validate_price_for_type(order_type: str, price: Optional[float] = None):
    if order_type in ["LIMIT", "STOP_MARKET"] and price is None:
        raise typer.BadParameter(f"Price is required for {order_type} orders.")
    if price is not None and price <= 0:
        raise typer.BadParameter("Price must be greater than zero.")
