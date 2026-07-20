"""
Display weather information in a clean and
formatted command-line interface.
"""


class WeatherDisplay:
    """
    Handles displaying weather information.
    """

    # =====================================================
    # Header
    # =====================================================

    @staticmethod
    def show_header():

        print("\n" + "=" * 60)
        print("        WEATHER DASHBOARD APPLICATION")
        print("=" * 60)

    # =====================================================
    # Current Weather
    # =====================================================

    @staticmethod
    def display_current_weather(weather):

        print("\nCurrent Weather")
        print("-" * 60)

        print(
            f"{weather['icon']} "
            f"{weather['city']}, {weather['country']}"
        )

        print(f"Condition      : {weather['condition']}")
        print(f"Temperature    : {weather['temperature_c']}°C")
        print(f"Feels Like     : {weather['feels_like_c']}°C")
        print(f"Humidity       : {weather['humidity']}%")
        print(f"Wind Speed     : {weather['wind_speed']} km/h")
        print(f"Wind Direction : {weather['wind_direction']}")
        print(f"Pressure       : {weather['pressure']} mb")
        print(f"Local Time     : {weather['local_time']}")
        print(f"Last Updated   : {weather['last_updated']}")

    # =====================================================
    # Forecast
    # =====================================================

    @staticmethod
    def display_forecast(forecast):

        print("\n5-Day Weather Forecast")
        print("-" * 60)

        for day in forecast:

            print(
                f"{day['icon']} "
                f"{day['date']}"
            )

            print(
                f"Max : {day['max_temp_c']}°C   "
                f"Min : {day['min_temp_c']}°C"
            )

            print(
                f"Humidity : {day['humidity']}%"
            )

            print(
                f"Rain Chance : "
                f"{day['chance_of_rain']}%"
            )

            print(
                f"Condition : {day['condition']}"
            )

            print("-" * 60)

    # =====================================================
    # Historical Weather
    # =====================================================

    @staticmethod
    def display_historical_weather(history):

        print("\nHistorical Weather")
        print("-" * 60)

        print(f"Date          : {history['date']}")
        print(f"Condition     : {history['condition']}")
        print(f"Temperature   : {history['avg_temp_c']}°C")
        print(f"Maximum Temp  : {history['max_temp_c']}°C")
        print(f"Minimum Temp  : {history['min_temp_c']}°C")
        print(f"Humidity      : {history['humidity']}%")

    # =====================================================
    # Weather Alerts
    # =====================================================

    @staticmethod
    def display_weather_alerts(alerts):

        print("\nWeather Alerts")
        print("-" * 60)

        if not alerts:

            print("No weather alerts available.")
            return

        for alert in alerts:

            print(f"Headline : {alert.get('headline')}")
            print(f"Severity : {alert.get('severity')}")
            print(f"Event    : {alert.get('event')}")
            print(f"Areas    : {alert.get('areas')}")
            print("-" * 60)

    # =====================================================
    # Compare Cities
    # =====================================================

    @staticmethod
    def display_city_comparison(first, second):

        print("\nCity Comparison")
        print("-" * 60)

        print(
            f"{first['city']} : "
            f"{first['temperature_c']}°C | "
            f"{first['condition']}"
        )

        print(
            f"{second['city']} : "
            f"{second['temperature_c']}°C | "
            f"{second['condition']}"
        )

    # =====================================================
    # Favourite Cities
    # =====================================================

    @staticmethod
    def display_favourites(favourites):

        print("\nFavourite Cities")
        print("-" * 60)

        if not favourites:

            print("No favourite cities saved.")
            return

        for index, city in enumerate(
            favourites,
            start=1
        ):

            print(f"{index}. {city}")

    # =====================================================
    # Messages
    # =====================================================

    @staticmethod
    def display_success(message):

        print(f"\nSUCCESS: {message}")

    @staticmethod
    def display_error(message):

        print(f"\nERROR: {message}")

    # =====================================================
    # Menu
    # =====================================================

    @staticmethod
    def show_menu():

        print("\nSelect an Option")
        print("-" * 60)

        print("1. Current Weather")
        print("2. 5-Day Forecast")
        print("3. Historical Weather")
        print("4. Search City")
        print("5. Weather Alerts")
        print("6. Compare Cities")
        print("7. Save Favourite City")
        print("8. View Favourite Cities")
        print("9. Export Weather Report")
        print("10. Detect Current Location")
        print("0. Exit")