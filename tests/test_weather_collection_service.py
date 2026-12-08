
from unittest.mock import patch

import pytest

from exceptions.weather_exceptions import (
    CityNotFoundError,
    WeatherAuthenticationError,
)
from services.weather_collection_service import (
    collect_weather_for_cities,
)


@patch("services.weather_collection_service.get_weather")
def test_collect_weather_for_cities_all_success(mock_get_weather):
    mock_get_weather.side_effect = [
        {"city": "Kochi", "temperature": 30},
        {"city": "Bengaluru", "temperature": 25},
    ]

    successful, failed = collect_weather_for_cities(
        ["Kochi", "Bengaluru"]
    )

    assert len(successful) == 2
    assert len(failed) == 0
    assert mock_get_weather.call_count == 2


@patch("services.weather_collection_service.get_weather")
def test_collect_weather_for_cities_partial_success(mock_get_weather):
    mock_get_weather.side_effect = [
        {"city": "Kochi", "temperature": 30},
        CityNotFoundError("City not found"),
        {"city": "Chennai", "temperature": 32},
    ]

    successful, failed = collect_weather_for_cities(
        ["Kochi", "InvalidCity", "Chennai"]
    )

    assert len(successful) == 2
    assert len(failed) == 1

    assert failed[0]["city"] == "InvalidCity"
    assert failed[0]["error"] == "City not found"

    assert mock_get_weather.call_count == 3


@patch("services.weather_collection_service.get_weather")
def test_collect_weather_for_cities_all_fail(mock_get_weather):
    mock_get_weather.side_effect = CityNotFoundError(
        "City not found"
    )

    successful, failed = collect_weather_for_cities(
        ["InvalidCity1", "InvalidCity2"]
    )

    assert successful == []
    assert len(failed) == 2


@patch("services.weather_collection_service.get_weather")
def test_authentication_error_stops_processing(mock_get_weather):
    mock_get_weather.side_effect = WeatherAuthenticationError(
        "Invalid API key"
    )

    with pytest.raises(WeatherAuthenticationError):
        collect_weather_for_cities(
            ["Kochi", "Bengaluru"]
        )

    mock_get_weather.assert_called_once_with("Kochi")


def test_collect_weather_for_empty_city_list():
    successful, failed = collect_weather_for_cities([])

    assert successful == []
    assert failed == []
