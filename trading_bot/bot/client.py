import os
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv
from .logging_config import setup_logger

logger = setup_logger()

def get_binance_client() -> Client:
    load_dotenv()
    
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        logger.error("API credentials not found in environment variables.")
        raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set.")
        
    try:
        # Initialize client for testnet futures
        client = Client(api_key, api_secret, testnet=True)
        
        # Explicitly setting the base URL for API interactions as requested
        client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
        
        # Ping to check connection
        client.futures_ping()
        logger.info("Successfully connected to Binance Futures Testnet.")
        return client
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception during initialization: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error connecting to Binance: {e}")
        raise
