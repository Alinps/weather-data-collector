
import logging
from config.logging_config import setup_logging
from pathlib import Path

from exceptions.weather_exceptions import WeatherError
from services.csv_export_service import export_weather_to_csv
from services.weather_collection_service import (
    collect_weather_for_cities,
)
from services.report_service import display_weather_report
from utils.input_handler import get_city_input


logger = logging.getLogger(__name__)

OUTPUT_DIR = Path(__file__).resolve().parent / "data" / "output"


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

        print(
            f"\nCollecting weather information for "
            f"{len(cities)} cities..."
        )

        successful_results, failed_results = (
            collect_weather_for_cities(cities)
        )

        display_weather_report(
            successful_results,
            failed_results,
        )

        if not successful_results:
            print("\nNo successful weather records to export.")
            logger.info("CSV export skipped: no successful records.")
            return

        try:
            report_path = export_weather_to_csv(
                successful_results,
                OUTPUT_DIR,
            )

            print(f"\nWeather report exported successfully: {report_path}")
            logger.info("Weather report exported to: %s", report_path)

        except (OSError, ValueError) as exc:
            logger.exception("Failed to export weather report: %s", exc)
            print(f"\nWeather data collected, but CSV export failed: {exc}")

    except WeatherError as exc:
        logger.exception("Weather application error: %s", exc)
        print(f"\nApplication error: {exc}")

    except (ValueError, OSError) as exc:
        logger.exception("Application execution failed: %s", exc)
        print(f"\nApplication error: {exc}")


if __name__ == "__main__":
    setup_logging()
    main()
