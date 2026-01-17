import os
from pydantic import Field
from pydantic_settings import BaseSettings
import requests
from typing import Optional
from dotenv import load_dotenv


load_dotenv()
class Settings(BaseSettings):
    weather_api_key: str = Field(..., alias="OPENWEATHER_API_KEY")
    exchange_api_key: str = Field(..., alias="EXCHANGERATE_API_KEY")


    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore"
    }


settings = Settings()