"""
Parse raw weather data received from the WeatherAPI
into a clean and readable format.
"""


class WeatherParser:
    """
    Convert API responses into dictionaries that are
    easy to display in the application.
    """

    # =====================================================
    # Weather Condition Icons
    # =====================================================

    WEATHER_ICONS = {
        "sun": "☀️",
        "clear": "🌙",
        "cloud": "☁️",
        "overcast": "☁️",
        "mist": "🌫️",
        "fog": "🌫️",
        "rain": "🌧️",
        "drizzle": "🌦️",
        "thunder": "⛈️",
        "storm": "⛈️",
        "snow": "❄️"
    }

    @classmethod
    def get_weather_icon(cls, condition):
        """
        Return a suitable weather icon based on
        the weather condition.
        """

        condition = condition.lower()

        for keyword, icon in cls.WEATHER_ICONS.items():
            if keyword in condition:
                return icon

        return "🌍"

    # =====================================================
    # Current Weather
    # =====================================================

    @classmethod
    def parse_current_weather(cls, weather_data):
        """
        Extract current weather information.
        """

        location = weather_data["location"]
        current = weather_data["current"]

        condition = current["condition"]["text"]

        return {
            "city": location["name"],
            "region": location["region"],
            "country": location["country"],
            "local_time": location["localtime"],
            "temperature_c": current["temp_c"],
            "temperature_f": current["temp_f"],
            "feels_like_c": current["feelslike_c"],
            "feels_like_f": current["feelslike_f"],
            "humidity": current["humidity"],
            "wind_speed": current["wind_kph"],
            "wind_direction": current["wind_dir"],
            "pressure": current["pressure_mb"],
            "condition": condition,
            "icon": cls.get_weather_icon(condition),
            "last_updated": current["last_updated"]
        }

    # =====================================================
    # Weather Forecast
    # =====================================================

    @classmethod
    def parse_forecast(cls, forecast_data):
        """
        Extract forecast information for each day.
        """

        forecast_list = []

        for day in forecast_data["forecast"]["forecastday"]:

            condition = day["day"]["condition"]["text"]

            forecast_list.append({

                "date": day["date"],

                "max_temp_c": day["day"]["maxtemp_c"],

                "min_temp_c": day["day"]["mintemp_c"],

                "max_temp_f": day["day"]["maxtemp_f"],

                "min_temp_f": day["day"]["mintemp_f"],

                "humidity": day["day"]["avghumidity"],

                "chance_of_rain": day["day"].get(
                    "daily_chance_of_rain",
                    0
                ),

                "condition": condition,

                "icon": cls.get_weather_icon(condition)

            })

        return forecast_list

    # =====================================================
    # Historical Weather
    # =====================================================

    @classmethod
    def parse_historical_weather(cls, history_data):
        """
        Extract historical weather details.
        """

        history = history_data["forecast"]["forecastday"][0]

        condition = history["day"]["condition"]["text"]

        return {
            "date": history["date"],
            "max_temp_c": history["day"]["maxtemp_c"],
            "min_temp_c": history["day"]["mintemp_c"],
            "avg_temp_c": history["day"]["avgtemp_c"],
            "humidity": history["day"]["avghumidity"],
            "condition": condition,
            "icon": cls.get_weather_icon(condition)
        }

    # =====================================================
    # Weather Alerts
    # =====================================================

    @staticmethod
    def parse_weather_alerts(alert_data):
        """
        Extract weather alerts safely.
        """

        if not alert_data:
            return []

        return alert_data.get("alert", [])

    # =====================================================
    # Temperature Conversion
    # =====================================================

    @staticmethod
    def celsius_to_fahrenheit(celsius):
        """
        Convert Celsius to Fahrenheit.
        """

        return round((celsius * 9 / 5) + 32, 2)

    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        """
        Convert Fahrenheit to Celsius.
        """

        return round((fahrenheit - 32) * 5 / 9, 2)