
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


def export_weather_to_csv(
    weather_results: list[dict[str, Any]],
    output_dir: Path,
) -> Path:
    """
    Export weather records to a timestamped CSV file.

    Args:
        weather_results: Successfully collected weather records.
        output_dir: Directory where the CSV file will be stored.

    Returns:
        Path to the generated CSV file.

    Raises:
        ValueError: If there are no weather records to export.
        OSError: If the output directory or file cannot be created.
    """
    if not weather_results:
        raise ValueError("No weather records available for export.")

    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = f"weather_report_{timestamp}.csv"
    file_path = output_dir / filename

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

    return file_path
