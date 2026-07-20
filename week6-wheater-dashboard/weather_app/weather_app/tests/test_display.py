from weather_app.weather_display import WeatherDisplay


def test_display_object():

    display = WeatherDisplay()

    assert display is not None


def test_header():

    WeatherDisplay.show_header()

    assert True