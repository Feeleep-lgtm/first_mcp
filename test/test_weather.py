# tests/test_weather.py
import pytest
import responses
import os
from tools.weather import get_weather


@responses.activate
def test_weather_success_lagos():
    responses.add(
        responses.GET,
        "https://api.openweathermap.org/data/2.5/weather",
        json={
            "cod": 200,
            "name": "Lagos",
            "sys": {"country": "NG"},
            "weather": [{"description": "scattered clouds"}],
            "main": {"temp": 28.0, "feels_like": 30.5, "humidity": 80},
            "wind": {"speed": 4.1},
            "dt": 1737105600
        },
        status=200
    )

    result = get_weather("Lagos")
    assert "Lagos, NG" in result
    assert "28.0°C" in result
    assert "scattered clouds" in result.lower()
    assert "Humidity: 80%" in result


@responses.activate
def test_weather_imperial_units():
    responses.add(
        responses.GET,
        "https://api.openweathermap.org/data/2.5/weather",
        json={
            "cod": 200,
            "name": "New York",
            "sys": {"country": "US"},
            "weather": [{"description": "clear sky"}],
            "main": {"temp": 68.0, "feels_like": 70.0, "humidity": 55},
            "wind": {"speed": 5.0},
        },
        status=200
    )

    result = get_weather("New York", units="imperial")
    assert "68.0°F" in result
    assert "clear sky" in result.lower()


@responses.activate
def test_weather_city_not_found():
    responses.add(
        responses.GET,
        "https://api.openweathermap.org/data/2.5/weather",
        json={"cod": "404", "message": "city not found"},
        status=404
    )

    with pytest.raises(ValueError) as exc_info:
        get_weather("NonExistentCity999")

    error_text = str(exc_info.value)
    assert "City or location not found" in error_text
    assert "Try a valid city name" in error_text
    assert "add country code" in error_text
    assert "Lagos,NG" in error_text


