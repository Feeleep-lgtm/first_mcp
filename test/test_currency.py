# tests/test_currency_converter.py
import re
import pytest
import responses
from tools.currency import convert_currency


@responses.activate
def test_currency_usd_to_ngn_success():
    responses.add(
        responses.GET,
        re.compile(r"https://v6.exchangerate-api.com/v6/.*/latest/USD"),
        json={
            "result": "success",
            "conversion_rates": {"NGN": 1650.75},
            "time_last_update_utc": "Sat, 17 Jan 2026 10:00:00 +0000"
        },
        status=200
    )

    result = convert_currency(500, "USD", "NGN")
    assert "825,375" in result or "825375" in result  # ignore formatting
    assert "1 USD = 1650" in result or "1 USD = 1,650" in result  # partial match
    assert "NGN" in result


@responses.activate
def test_currency_lowercase_and_decimal():
    responses.add(
        responses.GET,
        re.compile(r"https://v6.exchangerate-api.com/v6/.*/latest/EUR"),
        json={
            "result": "success",
            "conversion_rates": {"USD": 1.09},
        },
        status=200
    )

    result = convert_currency(99.99, "eur", "usd")
    assert "108.99" in result or "108.98" in result or "109" in result
    assert "1 EUR = 1.09" in result or "1 EUR = 1.0900" in result

@responses.activate
def test_currency_invalid_target_currency():
    responses.add(
        responses.GET,
        re.compile(r"https://v6.exchangerate-api.com/v6/.*/latest/USD"),
        json={"result": "success", "conversion_rates": {"EUR": 0.92}},
        status=200
    )

    with pytest.raises(ValueError) as exc_info:
        convert_currency(100, "USD", "XYZ")
    msg = str(exc_info.value).lower()
    assert "unsupported" in msg or "xyz" in msg


@responses.activate
def test_currency_api_failure():
    responses.add(
        responses.GET,
        re.compile(r"https://v6.exchangerate-api.com/v6/.*/latest/USD"),
        json={"result": "error", "error-type": "invalid_key"},
        status=400
    )

    with pytest.raises(ValueError) as exc_info:
        convert_currency(50, "USD", "EUR")
    msg = str(exc_info.value).lower()
    assert "api error" in msg or "invalid" in msg


