# tools/currency_converter.py
import os
import requests
from typing import Optional
from dotenv import load_dotenv
from core.config import settings

load_dotenv()

def convert_currency(
    amount: float,
    from_currency: str,
    to_currency: str
) -> str:
    """
    Convert an amount from one currency to another using current exchange rates.

    
    """
    exchange_api_key = settings.exchange_api_key

    
    if not exchange_api_key:
        raise ValueError("ExchangeRate-API key not found. Set EXCHANGERATE_API_KEY in .env file.")

    base_url = f"https://v6.exchangerate-api.com/v6/{exchange_api_key}/latest/{from_currency.upper()}"
    try:
        response = requests.get(base_url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data.get("result") != "success":
            raise ValueError(f"API error: {data.get('error-type', 'Unknown error')}")

        rates = data.get("conversion_rates", {})
        to_currency_upper = to_currency.upper()

        if to_currency_upper not in rates:
            raise ValueError(f"Unsupported currency: {to_currency}. Use standard 3-letter codes (e.g., USD, EUR, NGN, GBP).")

        rate = rates[to_currency_upper]
        converted = amount * rate

        return (
            f"{amount:,.2f} {from_currency.upper()} = **{converted:,.2f} {to_currency.upper()}**\n"
            f"Exchange rate: 1 {from_currency.upper()} = {rate:,.4f} {to_currency.upper()}\n"
            f"(Rates updated: {data.get('time_last_update_utc', 'recent')})"
        )

    except requests.exceptions.RequestException as e:
        raise ValueError(f"Failed to fetch exchange rates: {str(e)}")
    except ValueError as ve:
        raise ve