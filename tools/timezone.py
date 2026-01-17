import pytz
from datetime import datetime

def get_current_time_in_timezone(
    timezone: str = "Africa/Lagos"  
) -> str:
    """
    Get the current local time, date, and UTC offset for any given timezone.

    Parameters:
    - timezone: The name of the timezone (e.g., 'Africa/Lagos', 'America/New_York', 
      'Europe/London', 'Asia/Tokyo', 'UTC', 'Australia/Sydney'). 
      You can type any standard timezone name — no need to choose from a fixed list.

    Returns:
    - A formatted string like: '2026-01-16 18:45:23 WAT (UTC+0100)'

    Tips:
    - Use common city/region names (e.g., 'Asia/Dubai', 'Europe/Paris').
    - If unsure, valid names follow the 'Continent/City' format or special ones like 'UTC'.
    - Invalid input returns a clear error message with examples.
    """
    try:
        tz = pytz.timezone(timezone)
        now = datetime.now(tz)
        return now.strftime("%Y-%m-%d %H:%M:%S %Z (UTC%z)")
    except pytz.exceptions.UnknownTimeZoneError:
        valid_examples = [
            "Africa/Lagos", "America/New_York", "Europe/London", "Asia/Tokyo",
            "Australia/Sydney", "UTC", "Pacific/Auckland"
        ]
        raise ValueError(
            f"Unknown timezone: '{timezone}'.\n"
            f"Please use a valid pytz timezone name, such as:\n"
            f"  - {', '.join(valid_examples[:4])}\n"
            f"  - or others like 'Asia/Kolkata', 'America/Los_Angeles', etc.\n"
            f"Full list available in pytz.all_timezones if needed."
        )