
import logging

from exceptions.weather_exceptions import WeatherError
from services.weather_collection_service import (
    collect_weather_for_cities,
)
from utils.input_handler import get_city_input


logger = logging.getLogger(__name__)


def display_weather_results(
    successful_results: list[dict],
    failed_results: list[dict],
) -> None:
    """Display successful weather records and failed city requests."""

    print("\n" + "=" * 55)
    print("WEATHER COLLECTION RESULTS")
    print("=" * 55)

    if successful_results:
        print("\nSUCCESSFUL RESULTS")

        for weather in successful_results:
            print(f"\nCity: {weather['city']}")
            print(f"Temperature: {weather['temperature']} °C")
            print(f"Humidity: {weather['humidity']}%")
            print(f"Description: {weather['description']}")
            print(f"Wind speed: {weather['wind_speed']} m/s")

    if failed_results:
        print("\nFAILED RESULTS")

        for failure in failed_results:
            print(f"\nCity: {failure['city']}")
            print(f"Error: {failure['error']}")

    print("\n" + "=" * 55)
    print("COLLECTION SUMMARY")
    print("=" * 55)
    print(f"Total cities: {len(successful_results) + len(failed_results)}")
    print(f"Successful: {len(successful_results)}")
    print(f"Failed: {len(failed_results)}")
    print("=" * 55)


def main() -> None:
    """Run the weather data collection application."""

    try:
        while True:
            try:
                cities = get_city_input()
                break

            except ValueError as exc:
                print(f"\nInput error: {exc}")
                logger.warning("Invalid input: %s", exc)

        if not cities:
            print("No valid cities provided. Exiting application.")
            return

        print(f"\nCollecting weather information for {len(cities)} cities...")

        successful_results, failed_results = (
            collect_weather_for_cities(cities)
        )

        display_weather_results(
            successful_results,
            failed_results,
        )

    except WeatherError as exc:
        logger.exception("Weather application error: %s", exc)
        print(f"\nApplication error: {exc}")

    except (ValueError, OSError) as exc:
        logger.warning("Application input error: %s", exc)
        print(f"\nApplication error: {exc}")


if __name__ == "__main__":
    main()
