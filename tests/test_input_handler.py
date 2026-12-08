import csv

import pytest


from utils.input_handler import normalize_city_names
from utils.input_handler import get_manual_city_input
from utils.input_handler import read_cities_from_csv
from utils.input_handler import get_city_input

from pathlib import Path

from unittest.mock import patch







def test_normalize_city_names():
    cities = [" Kochi ", "Bengaluru", "Chennai"]

    result = normalize_city_names(cities)

    assert result == ["Kochi", "Bengaluru", "Chennai"]


def test_remove_duplicate_cities():
    cities = ["Kochi", "kochi", "KOCHI", "Bengaluru"]

    result = normalize_city_names(cities)

    assert result == ["Kochi", "Bengaluru"]


def test_remove_empty_city_names():
    cities = ["Kochi", "", "   ", "Chennai"]

    result = normalize_city_names(cities)

    assert result == ["Kochi", "Chennai"]


def test_preserve_first_occurrence():
    cities = ["kochi", "Kochi", "KOCHI"]

    result = normalize_city_names(cities)

    assert result == ["kochi"]


def test_empty_list():
    result = normalize_city_names([])

    assert result == []

    

@patch("builtins.input", return_value="invalid")
def test_get_city_input_invalid_choice(mock_input):
    with pytest.raises(
        ValueError,
        match="Invalid choice",
    ):
        get_city_input()

    mock_input.assert_called_once()





def test_manual_city_input():
    with patch(
        "builtins.input",
        return_value="Kochi, Bengaluru, Chennai"
    ):
        result = get_manual_city_input()

    assert result == ["Kochi", "Bengaluru", "Chennai"]


def test_manual_input_with_duplicates():
    with patch(
        "builtins.input",
        return_value="Kochi, kochi, Bengaluru"
    ):
        result = get_manual_city_input()

    assert result == ["Kochi", "Bengaluru"]


def test_manual_input_with_empty_values():
    with patch(
        "builtins.input",
        return_value="Kochi, , Chennai, "
    ):
        result = get_manual_city_input()

    assert result == ["Kochi", "Chennai"]


def test_empty_manual_input():
    with patch(
        "builtins.input",
        return_value=""
    ):
        result = get_manual_city_input()

    assert result == []




def test_read_cities_from_csv(tmp_path):
    csv_file = tmp_path / "cities.csv"

    csv_file.write_text(
        "city\nKochi\nBengaluru\nChennai\n",
        encoding="utf-8"
    )

    result = read_cities_from_csv(csv_file)

    assert result == ["Kochi", "Bengaluru", "Chennai"]


def test_read_csv_with_duplicates(tmp_path):
    csv_file = tmp_path / "cities.csv"

    csv_file.write_text(
        "city\nKochi\nkochi\nBengaluru\n",
        encoding="utf-8"
    )

    result = read_cities_from_csv(csv_file)

    assert result == ["Kochi", "Bengaluru"]


def test_read_csv_with_empty_values(tmp_path):
    csv_file = tmp_path / "cities.csv"

    csv_file.write_text(
        "city\nKochi\n\nChennai\n",
        encoding="utf-8"
    )

    result = read_cities_from_csv(csv_file)

    assert result == ["Kochi", "Chennai"]


def test_csv_file_not_found(tmp_path):
    csv_file = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        read_cities_from_csv(csv_file)


def test_csv_missing_city_column(tmp_path):
    csv_file = tmp_path / "cities.csv"

    csv_file.write_text(
        "location\nKochi\nBengaluru\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="city"):
        read_cities_from_csv(csv_file)


def test_empty_csv_file(tmp_path):
    csv_file = tmp_path / "cities.csv"
    csv_file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="empty"):
        read_cities_from_csv(csv_file)


def test_csv_with_utf8_bom(tmp_path):
    csv_file = tmp_path / "cities.csv"

    csv_file.write_text(
        "city\nKochi\nChennai\n",
        encoding="utf-8-sig"
    )

    result = read_cities_from_csv(csv_file)

    assert result == ["Kochi", "Chennai"]


#===============================================
# city input selection options
#===============================================
def test_get_city_input_manual():
    with patch(
        "builtins.input",
        side_effect=[
            "1",
            "Kochi, Bengaluru, Chennai"
        ]
    ):
        result = get_city_input()

    assert result == ["Kochi", "Bengaluru", "Chennai"]


def test_get_city_input_csv(tmp_path):
    csv_file = tmp_path / "cities.csv"

    csv_file.write_text(
        "city\nKochi\nBengaluru\n",
        encoding="utf-8"
    )

    with patch(
        "builtins.input",
        side_effect=["2", str(csv_file)]
    ):
        result = get_city_input()

    assert result == ["Kochi", "Bengaluru"]


def test_get_city_input_invalid_choice():
    with patch(
        "builtins.input",
        return_value="3"
    ):
        with pytest.raises(ValueError, match="Invalid choice"):
            get_city_input()


def test_get_city_input_csv_file_not_found():
    with patch(
        "builtins.input",
        side_effect=["2", "missing.csv"]
    ):
        with pytest.raises(FileNotFoundError):
            get_city_input()


def test_get_city_input_empty_manual():
    with patch(
        "builtins.input",
        side_effect=["1", ""]
    ):
        result = get_city_input()

    assert result == []

