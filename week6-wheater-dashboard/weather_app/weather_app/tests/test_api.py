from weather_app.weather_api import WeatherAPI


def test_weather_api_object():

    api = WeatherAPI()

    assert api is not None


def test_cache_file():

    api = WeatherAPI()

    cache = api._get_cache_file("Delhi")

    assert cache.name == "delhi.json"