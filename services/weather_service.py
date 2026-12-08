
import requests

from config.settings import get_api_key


BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def fetch_weather_data(city: str) -> dict:
    """
    Fetch current weather data for a city.

    Args:
        city: Name of the city.

    Returns:
        JSON response from OpenWeatherMap.

    Raises:
        requests.exceptions.RequestException:
            If the HTTP request fails.
    """
    params = {
        "q": city,
        "appid": get_api_key(),
        "units": "metric"
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    return response.json()
