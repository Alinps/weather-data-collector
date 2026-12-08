
import csv

import pytest

from services.csv_export_service import (
    CSV_FIELDNAMES,
    export_weather_to_csv,
)


@pytest.fixture
def sample_weather_results():
    return [
        {
            "city": "Kochi",
            "temperature": 29.5,
            "humidity": 78,
            "description": "light rain",
            "wind_speed": 3.5,
        },
        {
            "city": "Bengaluru",
            "temperature": 24.2,
            "humidity": 65,
            "description": "clouds",
            "wind_speed": 2.1,
        },
    ]


def test_export_weather_to_csv_creates_file(
    tmp_path,
    sample_weather_results,
):
    file_path = export_weather_to_csv(
        sample_weather_results,
        tmp_path,
    )

    assert file_path.exists()
    assert file_path.suffix == ".csv"


def test_export_weather_to_csv_writes_correct_headers(
    tmp_path,
    sample_weather_results,
):
    file_path = export_weather_to_csv(
        sample_weather_results,
        tmp_path,
    )

    with file_path.open(
        mode="r",
        newline="",
        encoding="utf-8",
    ) as csv_file:
        reader = csv.reader(csv_file)
        headers = next(reader)

    assert headers == CSV_FIELDNAMES


def test_export_weather_to_csv_writes_all_records(
    tmp_path,
    sample_weather_results,
):
    file_path = export_weather_to_csv(
        sample_weather_results,
        tmp_path,
    )

    with file_path.open(
        mode="r",
        newline="",
        encoding="utf-8",
    ) as csv_file:
        reader = csv.DictReader(csv_file)
        rows = list(reader)

    assert len(rows) == 2
    assert rows[0]["city"] == "Kochi"
    assert rows[0]["temperature"] == "29.5"
    assert rows[1]["city"] == "Bengaluru"


def test_export_weather_to_csv_creates_output_directory(
    tmp_path,
    sample_weather_results,
):
    output_dir = tmp_path / "reports" / "weather"

    file_path = export_weather_to_csv(
        sample_weather_results,
        output_dir,
    )

    assert output_dir.exists()
    assert file_path.exists()


def test_export_weather_to_csv_rejects_empty_results(tmp_path):
    with pytest.raises(ValueError, match="No weather records"):
        export_weather_to_csv([], tmp_path)


def test_export_weather_to_csv_uses_timestamped_filename(
    tmp_path,
    sample_weather_results,
):
    file_path = export_weather_to_csv(
        sample_weather_results,
        tmp_path,
    )

    assert file_path.name.startswith("weather_report_")
    assert file_path.name.endswith(".csv")




import pytest

from services.csv_export_service import export_weather_to_csv


def test_export_rejects_missing_required_fields(tmp_path):
    invalid_records = [
        {
            "city": "Kochi",
            "temperature": 29.5,
            "humidity": 78,
        }
    ]

    with pytest.raises(ValueError, match="missing fields"):
        export_weather_to_csv(invalid_records, tmp_path)


def test_export_rejects_non_dictionary_record(tmp_path):
    invalid_records = ["invalid record"]

    with pytest.raises(ValueError, match="must be a dictionary"):
        export_weather_to_csv(invalid_records, tmp_path)


def test_export_generates_unique_filename(tmp_path):
    weather = [
        {
            "city": "Kochi",
            "temperature": 29.5,
            "humidity": 78,
            "description": "light rain",
            "wind_speed": 3.5,
        }
    ]

    first_path = export_weather_to_csv(weather, tmp_path)
    second_path = export_weather_to_csv(weather, tmp_path)

    assert first_path.exists()
    assert second_path.exists()
    assert first_path != second_path


def test_export_does_not_overwrite_existing_report(tmp_path):
    weather = [
        {
            "city": "Kochi",
            "temperature": 29.5,
            "humidity": 78,
            "description": "light rain",
            "wind_speed": 3.5,
        }
    ]

    first_path = export_weather_to_csv(weather, tmp_path)
    original_content = first_path.read_text(encoding="utf-8")

    second_path = export_weather_to_csv(weather, tmp_path)

    assert first_path.read_text(encoding="utf-8") == original_content
    assert second_path != first_path




import csv

import pytest

from services.csv_export_service import export_weather_to_csv


def test_export_removes_incomplete_file_when_writing_fails(
    tmp_path,
    monkeypatch,
):
    weather = [
        {
            "city": "Kochi",
            "temperature": 29.5,
            "humidity": 78,
            "description": "light rain",
            "wind_speed": 3.5,
        }
    ]

    def raise_write_error(self, rows):
        raise OSError("Simulated CSV writing failure")

    monkeypatch.setattr(
        csv.DictWriter,
        "writerows",
        raise_write_error,
    )

    with pytest.raises(OSError, match="Simulated CSV writing failure"):
        export_weather_to_csv(weather, tmp_path)

    csv_files = list(tmp_path.glob("*.csv"))

    assert csv_files == []


def test_export_propagates_directory_creation_error(
    tmp_path,
    monkeypatch,
):
    weather = [
        {
            "city": "Kochi",
            "temperature": 29.5,
            "humidity": 78,
            "description": "light rain",
            "wind_speed": 3.5,
        }
    ]

    def raise_permission_error(*args, **kwargs):
        raise PermissionError("Permission denied")

    monkeypatch.setattr(
        type(tmp_path),
        "mkdir",
        raise_permission_error,
    )

    with pytest.raises(PermissionError, match="Permission denied"):
        export_weather_to_csv(weather, tmp_path / "reports")
