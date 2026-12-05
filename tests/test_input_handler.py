
from utils.input_handler import normalize_city_names

from unittest.mock import patch

from utils.input_handler import get_manual_city_input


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
