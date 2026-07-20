from weather_app.weather_parser import WeatherParser


def test_celsius_to_fahrenheit():

    assert (
        WeatherParser.celsius_to_fahrenheit(0)
        == 32
    )


def test_fahrenheit_to_celsius():

    assert (
        WeatherParser.fahrenheit_to_celsius(32)
        == 0
    )


def test_weather_icon():

    assert (
        WeatherParser.get_weather_icon("Sunny")
        == "☀️"
    )