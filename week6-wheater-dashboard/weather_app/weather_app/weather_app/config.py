"""
Configuration file for the Weather Dashboard Application.

This module stores all application constants, API URLs,
directory paths, and environment variables used
throughout the project.

Author : Deeksha
"""

import os
from pathlib import Path

from dotenv import load_dotenv


# Load environment variables from the .env file
load_dotenv()


# ==========================================================
# Project Directories
# ==========================================================

# Root directory of the project
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directory
DATA_DIR = BASE_DIR / "data"

# Cache directory
CACHE_DIR = DATA_DIR / "cache"

# Favourite cities file
FAVOURITES_FILE = DATA_DIR / "favorites.json"

# CSV export file
CSV_EXPORT_FILE = DATA_DIR / "weather_report.csv"

# Create required directories if they don't exist
DATA_DIR.mkdir(exist_ok=True)
CACHE_DIR.mkdir(exist_ok=True)


# ==========================================================
# Weather API Configuration
# ==========================================================

# Read API key from the .env file
API_KEY = os.getenv("WEATHER_API_KEY")

# Base URL of WeatherAPI
BASE_URL = "https://api.weatherapi.com/v1"

# API Endpoints
CURRENT_WEATHER_URL = f"{BASE_URL}/current.json"
FORECAST_URL = f"{BASE_URL}/forecast.json"
HISTORY_URL = f"{BASE_URL}/history.json"
SEARCH_URL = f"{BASE_URL}/search.json"


# ==========================================================
# Application Settings
# ==========================================================

# Cache validity time (in seconds)
CACHE_EXPIRY_TIME = 600

# Default temperature unit
DEFAULT_UNIT = "C"

# Maximum forecast days supported
FORECAST_DAYS = 5

# Request timeout
REQUEST_TIMEOUT = 10