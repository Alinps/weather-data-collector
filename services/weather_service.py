
import requests

from requests.exceptions import (
    ConnectionError as RequestsConnectionError,
    Timeout,
)

from config.settings import get_api_key

from exceptions.weather_exceptions import (
    CityNotFoundError,
    RateLimitError,
    WeatherAuthenticationError,
    WeatherRequestError,
    WeatherServiceUnavailableError,
    WeatherConnectionError,
    WeatherTimeoutError,
    
)

from services.retry_handler import execute_with_retry




BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def _handle_http_error(response: requests.Response) -> None:
    """
    Convert unsuccessful HTTP responses into application-specific exceptions.
    """
    status_code = response.status_code

    if status_code == 401:
        raise WeatherAuthenticationError(
            "Invalid or unauthorized OpenWeatherMap API key."
        )

    if status_code == 404:
        raise CityNotFoundError(
            "The requested city was not found."
        )

    if status_code == 429:
        raise RateLimitError(
            "OpenWeatherMap API rate limit exceeded.",
            retry_after=response.headers.get("Retry-After"),
        )

    if 500 <= status_code <= 599:
        raise WeatherServiceUnavailableError(
            "OpenWeatherMap service is currently unavailable."
        )

    raise WeatherRequestError(
        f"Weather API request failed with HTTP status {status_code}."
    )


def fetch_weather_data(city: str) -> dict:
    """
    Fetch current weather data for a city.
    """
    params = {
        "q": city,
        "appid": get_api_key(),
        "units": "metric",
    }

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=10,
        )

    except Timeout as exc:
        raise WeatherTimeoutError(
            "Weather API request timed out."
        ) from exc

    except RequestsConnectionError as exc:
        raise WeatherConnectionError(
            "Unable to connect to the weather API."
        ) from exc

    if not response.ok:
        _handle_http_error(response)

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
    Retrieve weather information with automatic retry support.
    """
    raw_weather_data = execute_with_retry(
        lambda: fetch_weather_data(city)
    )

    return extract_weather_information(raw_weather_data)
