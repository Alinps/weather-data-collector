
import logging

from exceptions.weather_exceptions import (
    CityNotFoundError,
    RateLimitError,
    WeatherNetworkError,
    WeatherServiceUnavailableError,
)
from services.weather_service import get_weather


logger = logging.getLogger(__name__)


CITY_PROCESSING_ERRORS = (
    CityNotFoundError,
    RateLimitError,
    WeatherNetworkError,
    WeatherServiceUnavailableError,
)


def collect_weather_for_cities(
    cities: list[str],
) -> tuple[list[dict], list[dict]]:
    """
    Collect weather information for multiple cities.

    Individual city failures are recorded without stopping
    the processing of remaining cities.

    Returns:
        A tuple containing:
        - Successfully collected weather records.
        - Failed city records with error messages.
    """
    successful_results = []
    failed_results = []

    for city in cities:
        try:
            weather = get_weather(city)
            successful_results.append(weather)

            logger.info("Weather collected successfully for %s", city)

        except CITY_PROCESSING_ERRORS as exc:
            failed_results.append({
                "city": city,
                "error": str(exc),
            })

            logger.warning(
                "Weather collection failed for %s: %s",
                city,
                exc,
            )

    return successful_results, failed_results
