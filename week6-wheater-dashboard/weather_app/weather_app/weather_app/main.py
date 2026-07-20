'''
Name: Deeksha
Project: Weather Dashboard
Description: A feature-rich Python Weather Dashboard built with WeatherAPI. It allows users to view current weather, 5-day forecasts, historical weather, weather alerts, search and compare cities, manage favorite locations, detect current location, cache data, and export reports to CSV.
'''



"""
Main entry point for the Weather Dashboard Application.
"""

from weather_api import WeatherAPI
from weather_parser import WeatherParser
from weather_display import WeatherDisplay


def get_temperature_unit():
    """
    Ask the user to choose the preferred
    temperature unit.
    """

    while True:

        unit = input(
            "\nSelect temperature unit (C/F): "
        ).strip().upper()

        if unit in ("C", "F"):
            return unit

        print("Invalid choice. Please enter C or F.")


def show_current_weather(api, parser, display):
    """
    Display current weather.
    """

    city = input("\nEnter city name: ").strip()

    weather_data = api.fetch_current_weather(city)

    if not weather_data:
        display.display_error(
            "Unable to fetch weather information."
        )
        return

    parsed_weather = parser.parse_current_weather(
        weather_data
    )

    unit = get_temperature_unit()

    if unit == "F":

        parsed_weather["temperature_c"] = (
            parsed_weather["temperature_f"]
        )

        parsed_weather["feels_like_c"] = (
            parsed_weather["feels_like_f"]
        )

    display.display_current_weather(
        parsed_weather
    )


def show_weather_forecast(api, parser, display):
    """
    Display weather forecast.
    """

    city = input("\nEnter city name: ").strip()

    forecast_data = api.fetch_weather_forecast(
        city
    )

    if not forecast_data:

        display.display_error(
            "Unable to fetch forecast."
        )
        return

    forecast = parser.parse_forecast(
        forecast_data
    )

    display.display_forecast(
        forecast
    )


def show_historical_weather(api, parser, display):
    """
    Display historical weather.
    """

    city = input("\nEnter city name: ").strip()

    date = input(
        "Enter date (YYYY-MM-DD): "
    ).strip()

    history_data = api.fetch_historical_weather(
        city,
        date
    )

    if not history_data:

        display.display_error(
            "Unable to fetch historical weather."
        )
        return

    history = parser.parse_historical_weather(
        history_data
    )

    display.display_historical_weather(
        history
    )

def search_city(api, display):
        """
        Search matching cities.
        """

        city = input("\nEnter city name: ").strip()

        cities = api.search_city(city)

        if not cities:
            display.display_error("No matching cities found.")
            return

        print("\nMatching Cities")
        print("-" * 60)

        for index, city in enumerate(cities, start=1):
            print(
                f"{index}. "
                f"{city['name']}, "
                f"{city['region']}, "
                f"{city['country']}"
            )

def show_weather_alerts(api, parser, display):
        """
        Display weather alerts.
        """

        city = input("\nEnter city name: ").strip()

        alert_data = api.fetch_weather_alerts(
            city
        )

        alerts = parser.parse_weather_alerts(
            alert_data
        )

        display.display_weather_alerts(
            alerts
        )

def compare_cities(api, parser, display):
        """
        Compare weather of two cities.
        """

        first_city = input(
            "\nEnter first city: "
        ).strip()

        second_city = input(
            "Enter second city: "
        ).strip()

        comparison = api.compare_cities(
            first_city,
            second_city
        )

        if not comparison:

            display.display_error(
                "Comparison could not be completed."
            )
            return

        first_weather = parser.parse_current_weather(
            comparison[0]
        )

        second_weather = parser.parse_current_weather(
            comparison[1]
        )

        display.display_city_comparison(
            first_weather,
            second_weather
        )


def save_favourite_city(api, display):
        """
        Save a city as favourite.
        """

        city = input(
            "\nEnter city name: "
        ).strip()

        api.save_favorite(
            city
        )

        display.display_success(
            "Favourite city saved."
        )


def view_favourite_cities(api, display):
        """
        Display all favourite cities.
        """

        favourites = api.load_favorites()

        display.display_favourites(
            favourites
        )


def export_weather_report(api, display):
        """
        Export weather report to CSV.
        """

        city = input(
            "\nEnter city name: "
        ).strip()

        weather_data = api.fetch_current_weather(
            city
        )

        if not weather_data:

            display.display_error(
                "Unable to export report."
            )
            return

        api.export_weather_to_csv(
            weather_data
        )

        display.display_success(
            "Weather report exported."
        )


def detect_current_location(api):
        """
        Detect current location using IP.
        """

        location = api.detect_current_location()

        if not location:

            print("\nUnable to detect location.")
            return

        print("\nCurrent Location")
        print("-" * 60)

        print(f"City    : {location['name']}")
        print(f"Region  : {location['region']}")
        print(f"Country : {location['country']}")

def main():
            """
            Run the Weather Dashboard Application.
            """

            api = WeatherAPI()
            parser = WeatherParser()
            display = WeatherDisplay()

            while True:

                display.show_header()
                display.show_menu()

                choice = input(
                    "\nEnter your choice: "
                ).strip()

                if choice == "1":

                    show_current_weather(
                        api,
                        parser,
                        display
                    )

                elif choice == "2":

                    show_weather_forecast(
                        api,
                        parser,
                        display
                    )

                elif choice == "3":

                    show_historical_weather(
                        api,
                        parser,
                        display
                    )

                elif choice == "4":
                    
                    search_city(api, display)

                elif choice == "5":

                    show_weather_alerts(
                        api,
                        parser,
                        display
                    )

                elif choice == "6":

                    compare_cities(
                        api,
                        parser,
                        display
                    )

                elif choice == "7":

                    save_favourite_city(
                        api,
                        display
                    )

                elif choice == "8":

                    view_favourite_cities(
                        api,
                        display
                    )

                elif choice == "9":

                    export_weather_report(
                        api,
                        display
                    )

                elif choice == "10":

                    detect_current_location(
                        api
                    )

                elif choice == "0":

                    print(
                        "\nThank you for using the "
                        "Weather Dashboard Application."
                    )

                    break

                else:

                    display.display_error(
                        "Invalid menu option."
                    )

                input(
                    "\nPress Enter to continue..."
                )


if __name__ == "__main__":
   main()

