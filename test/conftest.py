import pytest
from core.config import Settings


@pytest.fixture(autouse=True)
def fresh_settings(monkeypatch):
    # Optional: set default empty for safety
    monkeypatch.setenv("OPENWEATHER_API_KEY", "")
    
    # Force Pydantic to re-read env vars
    from core import config
    config.settings = Settings()  # re-create the global object
    
    yield