"""
This module handles all Weather API operations,
including current weather, forecast, caching,
favorites, comparison and CSV export.
"""

import csv
import json
import time
from pathlib import Path

import requests

from config import (
    API_KEY,
    CURRENT_WEATHER_URL,
    FORECAST_URL,
    HISTORY_URL,
    SEARCH_URL,
    CACHE_DIR,
    CACHE_EXPIRY_TIME,
    CSV_EXPORT_FILE,
    REQUEST_TIMEOUT,
    FAVOURITES_FILE
)


class WeatherAPI:
    """
    Handles all communication with the Weather API.
    """

    def __init__(self):
        """
        Initialize the Weather API client.
        """

        if not API_KEY:
            raise ValueError(
                "API Key not found. "
                "Please add WEATHER_API_KEY in the .env file."
            )

        self.api_key = API_KEY

    # =====================================================
    # Cache Methods
    # =====================================================

    def _get_cache_file(self, city_name):
        """
        Generate cache file path for a city.
        """

        safe_city = city_name.lower().replace(" ", "_")

        return CACHE_DIR / f"{safe_city}.json"

    def load_cache(self, city_name):
        """
        Load cached weather data if available.
        """

        cache_file = self._get_cache_file(city_name)

        if not cache_file.exists():
            return None

        with open(cache_file, "r", encoding="utf-8") as file:
            cache_data = json.load(file)

        current_time = time.time()

        cache_age = current_time - cache_data["timestamp"]

        if cache_age > CACHE_EXPIRY_TIME:
            return None

        print(
            f"\nAPI Status : Using cached data "
            f"({int(cache_age // 60)} minutes old)"
        )

        return cache_data["weather"]

    def save_cache(self, city_name, weather_data):
        """
        Save weather response into cache.
        """

        cache_file = self._get_cache_file(city_name)

        cache_data = {
            "timestamp": time.time(),
            "weather": weather_data
        }

        with open(cache_file, "w", encoding="utf-8") as file:
            json.dump(cache_data, file, indent=4)

    # =====================================================
    # Helper Method
    # =====================================================

    def _make_request(self, url, parameters):
        """
        Send request to WeatherAPI
        with proper error handling.
        """

        try:

            response = requests.get(
                url,
                params=parameters,
                timeout=REQUEST_TIMEOUT
            )

            if response.status_code == 200:
                return response.json()

            if response.status_code == 400:
                print("\nInvalid request.")
                return None

            if response.status_code == 401:
                print("\nInvalid API Key.")
                return None

            if response.status_code == 403:
                print("\nAccess denied.")
                return None

            if response.status_code == 404:
                print("\nCity not found.")
                return None

            print(
                f"\nAPI Error : {response.status_code}"
            )

            return None

        except requests.exceptions.Timeout:
            print("\nRequest timed out.")

        except requests.exceptions.ConnectionError:
            print("\nInternet connection error.")

        except requests.exceptions.RequestException as error:
            print(f"\nRequest Error : {error}")

        return None

    # =====================================================
    # Current Weather
    # =====================================================

    def fetch_current_weather(self, city_name):
        """
        Fetch current weather details.
        """

        cached_weather = self.load_cache(city_name)

        if cached_weather:
            return cached_weather

        parameters = {
            "key": self.api_key,
            "q": city_name
        }

        weather_data = self._make_request(
            CURRENT_WEATHER_URL,
            parameters
        )

        if weather_data:
            self.save_cache(
                city_name,
                weather_data
            )

        return weather_data
    
    # =====================================================
    # Weather Forecast
    # =====================================================

    def fetch_weather_forecast(self, city_name, days=5):
        """
        Fetch weather forecast for the specified number of days.
        """

        parameters = {
            "key": self.api_key,
            "q": city_name,
            "days": days,
            "alerts": "yes"
        }

        return self._make_request(
            FORECAST_URL,
            parameters
        )

    # =====================================================
    # Historical Weather
    # =====================================================

    def fetch_historical_weather(self, city_name, date):
        """
        Fetch historical weather data for a given date.
        Date format: YYYY-MM-DD
        """

        parameters = {
            "key": self.api_key,
            "q": city_name,
            "dt": date
        }

        return self._make_request(
            HISTORY_URL,
            parameters
        )

    # =====================================================
    # Search City
    # =====================================================

    def search_city(self, city_name):
        """
        Search matching cities using the WeatherAPI search endpoint.
        """

        parameters = {
            "key": self.api_key,
            "q": city_name
        }

        return self._make_request(
            SEARCH_URL,
            parameters
        )

    # =====================================================
    # Weather Alerts
    # =====================================================

    def fetch_weather_alerts(self, city_name):
        """
        Fetch weather alerts for a city.
        """

        parameters = {
            "key": self.api_key,
            "q": city_name,
            "days": 1,
            "alerts": "yes"
        }

        weather_data = self._make_request(
            FORECAST_URL,
            parameters
        )

        if weather_data:
            return weather_data.get("alerts", {})

        return {}

    # =====================================================
    # Detect Current Location
    # =====================================================

    def detect_current_location(self):
        """
        Detect user's current location using IP address.
        """

        parameters = {
            "key": self.api_key,
            "q": "auto:ip"
        }

        weather_data = self._make_request(
            CURRENT_WEATHER_URL,
            parameters
        )

        if weather_data:
            return weather_data.get("location", {})

        return {}
    
    # =====================================================
    # Favourite Cities
    # =====================================================

    def load_favorites(self):
        """
        Load favourite cities from the JSON file.
        """

        if not FAVOURITES_FILE.exists():

            with open(
                FAVOURITES_FILE,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump([], file, indent=4)

        with open(
            FAVOURITES_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def save_favorite(self, city_name):
        """
        Save a city to favourites.
        """

        favourite_cities = self.load_favorites()

        city_name = city_name.title()

        if city_name not in favourite_cities:

            favourite_cities.append(city_name)

            with open(
                FAVOURITES_FILE,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    favourite_cities,
                    file,
                    indent=4
                )

            print(f"\n{city_name} added to favourites.")

        else:

            print(f"\n{city_name} already exists in favourites.")

    # =====================================================
    # CSV Export
    # =====================================================

    def export_weather_to_csv(self, weather_data):
        """
        Export weather information to a CSV file.
        """

        file_exists = Path(CSV_EXPORT_FILE).exists()

        with open(
            CSV_EXPORT_FILE,
            "a",
            newline="",
            encoding="utf-8"
        ) as csv_file:

            writer = csv.writer(csv_file)

            if not file_exists:

                writer.writerow([
                    "City",
                    "Country",
                    "Temperature (°C)",
                    "Humidity (%)",
                    "Wind Speed (km/h)",
                    "Condition"
                ])

            writer.writerow([
                weather_data["location"]["name"],
                weather_data["location"]["country"],
                weather_data["current"]["temp_c"],
                weather_data["current"]["humidity"],
                weather_data["current"]["wind_kph"],
                weather_data["current"]["condition"]["text"]
            ])

        print("\nWeather report exported successfully.")

    # =====================================================
    # Compare Cities
    # =====================================================

    def compare_cities(
        self,
        first_city,
        second_city
    ):
        """
        Compare current weather of two cities.
        """

        first_weather = self.fetch_current_weather(
            first_city
        )

        second_weather = self.fetch_current_weather(
            second_city
        )

        if not first_weather or not second_weather:
            return None

        return first_weather, second_weather
    