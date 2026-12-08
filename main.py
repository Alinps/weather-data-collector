
import logging

from exceptions.weather_exceptions import WeatherError
from services.weather_collection_service import (
    collect_weather_for_cities,
)
from utils.input_handler import get_city_input
from services.report_service import display_weather_report


logger = logging.getLogger(__name__)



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

        display_weather_report(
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
