# tests/test_timezone.py
import pytest
from datetime import datetime
from tools.timezone import get_current_time_in_timezone
import pytz


def test_valid_timezone_returns_formatted_string():
    result = get_current_time_in_timezone("Africa/Lagos")
    assert isinstance(result, str)
    assert len(result) >= 25  # rough length check
    assert any(sub in result for sub in ["UTC+", "UTC-", "WAT"])  # should have offset or zone name
    assert "-" in result[:10]  # has date part YYYY-MM-DD


def test_default_is_africa_lagos():
    default_result = get_current_time_in_timezone()
    explicit_result = get_current_time_in_timezone("Africa/Lagos")
    assert default_result == explicit_result


def test_utc_timezone():
    result = get_current_time_in_timezone("UTC")
    assert "UTC" in result
    assert "(UTC+0000)" in result or "(UTC+0000)" in result  # depending on DST, but UTC is fixed


def test_invalid_timezone_raises_clear_error():
    with pytest.raises(ValueError) as exc_info:
        get_current_time_in_timezone("Europe/NonExistentCity123")
    
    error_msg = str(exc_info.value)
    assert "Unknown timezone" in error_msg
    assert "Africa/Lagos" in error_msg or "America/New_York" in error_msg  # examples are present


def test_common_alias_timezone():
    result = get_current_time_in_timezone("Europe/London")
    assert "Europe/London" in str(pytz.timezone("Europe/London"))  # just checking it doesn't crash
    assert len(result) > 20