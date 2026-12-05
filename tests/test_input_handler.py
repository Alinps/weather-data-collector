
from utils.input_handler import normalize_city_names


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
