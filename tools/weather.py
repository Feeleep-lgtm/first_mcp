# tools/weather.py
import requests
from typing import Optional
from core.config import settings   # ← this is your only dependency for config


def get_weather(
    location: str,
    units: str = "metric"  # "metric" → °C, "imperial" → °F
) -> str:
    """
    Get current weather conditions for a city, zip code, or location using OpenWeatherMap API.

    Parameters:
    - location: City name (e.g., 'Lagos'), zip code ('100001'), or 'City,Country' ('Lagos,NG')
    - units: 'metric' for Celsius/m/s, 'imperial' for Fahrenheit/mph (default: metric)

    Returns:
    - Formatted weather string
    - Raises ValueError on missing key, invalid location, network/API errors
    """
    weather_api_key = settings.weather_api_key

    

    if not weather_api_key:
        raise ValueError(
            "OpenWeatherMap API key not found. "
            "Please set OPENWEATHER_API_KEY in your .env file."
        )

    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": location,
        "appid": weather_api_key,
        "units": units,
        "lang": "en"
    }

    try:
        response = requests.get(base_url, params=params, timeout=10)

        if response.status_code == 404:
            raise ValueError(
                "City or location not found. "
                "Try a valid city name, zip code, or add country code (e.g., 'Lagos,NG')."
            )

        response.raise_for_status()

        data = response.json()

        if data.get("cod") != 200:
            raise ValueError(f"API error: {data.get('message', 'Unknown error')}")

        weather = data["weather"][0]
        main = data["main"]
        wind = data["wind"]

        condition = weather["description"].capitalize()
        temp = main["temp"]
        feels_like = main["feels_like"]
        humidity = main["humidity"]
        wind_speed = wind["speed"]
        city = data["name"]
        country = data["sys"]["country"]

        unit_symbol = "°C" if units == "metric" else "°F"
        wind_unit = "m/s" if units == "metric" else "mph"

        return (
            f"Current weather in **{city}, {country}**:\n"
            f"• Condition: {condition}\n"
            f"• Temperature: {temp}{unit_symbol} (feels like {feels_like}{unit_symbol})\n"
            f"• Humidity: {humidity}%\n"
            f"• Wind: {wind_speed} {wind_unit}\n"
            f"• Updated: {data.get('dt', 'recent')}"
        )

    except requests.exceptions.RequestException as e:
        raise ValueError(f"Failed to fetch weather: {str(e)}")
    except KeyError:
        raise ValueError("Unexpected response format from weather API")
    except ValueError as ve:
        raise ve