
import csv
from datetime import datetime
from pathlib import Path
from typing import Any


CSV_FIELDNAMES = [
    "city",
    "temperature",
    "humidity",
    "description",
    "wind_speed",
]


def _validate_weather_records(
    weather_results: list[dict[str, Any]],
) -> None:
    """Validate that all weather records contain the required fields."""
    if not weather_results:
        raise ValueError("No weather records available for export.")

    for index, record in enumerate(weather_results):
        if not isinstance(record, dict):
            raise ValueError(
                f"Weather record at index {index} must be a dictionary."
            )

        missing_fields = [
            field
            for field in CSV_FIELDNAMES
            if field not in record
        ]

        if missing_fields:
            raise ValueError(
                f"Weather record at index {index} is missing fields: "
                f"{', '.join(missing_fields)}"
            )


def _generate_output_path(output_dir: Path) -> Path:
    """Generate a unique timestamped CSV filename."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    base_name = f"weather_report_{timestamp}"
    file_path = output_dir / f"{base_name}.csv"

    counter = 1

    while file_path.exists():
        file_path = output_dir / f"{base_name}_{counter}.csv"
        counter += 1

    return file_path


def export_weather_to_csv(
    weather_results: list[dict[str, Any]],
    output_dir: Path,
) -> Path:
    """Export validated weather records to a unique CSV file."""
    _validate_weather_records(weather_results)

    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = _generate_output_path(output_dir)

    try:
        with file_path.open(
            mode="x",
            newline="",
            encoding="utf-8",
        ) as csv_file:
            writer = csv.DictWriter(
                csv_file,
                fieldnames=CSV_FIELDNAMES,
                extrasaction="ignore",
            )

            writer.writeheader()
            writer.writerows(weather_results)

    except OSError:
        # Remove an incomplete report if file writing failed.
        file_path.unlink(missing_ok=True)
        raise

    return file_path
