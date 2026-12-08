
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




def extract_weather_information(weather_data: dict) -> dict:
    """
    Extract required weather information from API response.

    Args:
        weather_data: JSON response from OpenWeatherMap.

    Returns:
        Dictionary containing standardized weather information.

    Raises:
        ValueError: If required weather information is missing
                    or has an invalid structure.
    """
    try:
        weather_info = {
            "city": weather_data["name"],
            "temperature": weather_data["main"]["temp"],
            "humidity": weather_data["main"]["humidity"],
            "description": weather_data["weather"][0]["description"],
            "wind_speed": weather_data["wind"]["speed"]
        }

    except (KeyError, IndexError, TypeError) as exc:
        raise ValueError(
            "Invalid weather API response structure."
        ) from exc

    return weather_info




def get_weather(city: str) -> dict:
    """
    Retrieve and extract current weather information for a city.

    Args:
        city: Name of the city.

    Returns:
        Standardized weather information dictionary.
    """
    raw_weather_data = fetch_weather_data(city)

    return extract_weather_information(raw_weather_data)
