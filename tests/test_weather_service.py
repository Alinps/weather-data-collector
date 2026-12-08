import pytest
import requests

from unittest.mock import patch, Mock

from services.weather_service import fetch_weather_data

from exceptions.weather_exceptions import (
    CityNotFoundError,
    RateLimitError,
    WeatherAuthenticationError,
    WeatherRequestError,
    WeatherServiceUnavailableError,
    WeatherConnectionError,
    WeatherTimeoutError,
)




@patch("services.weather_service.get_api_key")
@patch("services.weather_service.requests.get")
def test_fetch_weather_data_success(
    mock_get,
    mock_get_api_key
):
    mock_get_api_key.return_value = "test_api_key"

    mock_response = mock_get.return_value

    mock_response.json.return_value = {
        "name": "Kochi",
        "main": {
            "temp": 29.5,
            "humidity": 78
        }
    }

    mock_response.raise_for_status.return_value = None

    result = fetch_weather_data("Kochi")

    assert result["name"] == "Kochi"

    mock_get.assert_called_once_with(
        "https://api.openweathermap.org/data/2.5/weather",
        params={
            "q": "Kochi",
            "appid": "test_api_key",
            "units": "metric"   
        },
        timeout=10
    )


@patch("services.weather_service.get_api_key")
@patch("services.weather_service.requests.get")
def test_fetch_weather_data_http_error(
    mock_get,
    mock_get_api_key
):
    mock_get_api_key.return_value = "test_api_key"

    mock_get.return_value.raise_for_status.side_effect = (
        requests.exceptions.HTTPError("404 Client Error")
    )

    with pytest.raises(requests.exceptions.HTTPError):
        fetch_weather_data("InvalidCity")


@patch("services.weather_service.get_api_key")
@patch("services.weather_service.requests.get")
def test_fetch_weather_data_timeout(
    mock_get,
    mock_get_api_key
):
    mock_get_api_key.return_value = "test_api_key"

    mock_get.side_effect = requests.exceptions.Timeout(
        "Request timed out"
    )

    with pytest.raises(requests.exceptions.Timeout):
        fetch_weather_data("Kochi")


@patch("services.weather_service.get_api_key")
@patch("services.weather_service.requests.get")
def test_fetch_weather_data_connection_error(
    mock_get,
    mock_get_api_key
):
    mock_get_api_key.return_value = "test_api_key"

    mock_get.side_effect = requests.exceptions.ConnectionError(
        "Connection failed"
    )

    with pytest.raises(requests.exceptions.ConnectionError):
        fetch_weather_data("Kochi")




from services.weather_service import extract_weather_information


@pytest.fixture
def sample_weather_data():
    return {
        "name": "Kochi",
        "main": {
            "temp": 29.5,
            "humidity": 78
        },
        "weather": [
            {
                "description": "scattered clouds"
            }
        ],
        "wind": {
            "speed": 3.5
        }
    }


def test_extract_weather_information(sample_weather_data):
    result = extract_weather_information(sample_weather_data)

    assert result == {
        "city": "Kochi",
        "temperature": 29.5,
        "humidity": 78,
        "description": "scattered clouds",
        "wind_speed": 3.5
    }


def test_extract_weather_missing_temperature(sample_weather_data):
    del sample_weather_data["main"]["temp"]

    with pytest.raises(ValueError, match="Invalid weather API response"):
        extract_weather_information(sample_weather_data)


def test_extract_weather_empty_weather_list(sample_weather_data):
    sample_weather_data["weather"] = []

    with pytest.raises(ValueError, match="Invalid weather API response"):
        extract_weather_information(sample_weather_data)


def test_extract_weather_missing_wind(sample_weather_data):
    del sample_weather_data["wind"]

    with pytest.raises(ValueError, match="Invalid weather API response"):
        extract_weather_information(sample_weather_data)


def test_extract_weather_missing_city(sample_weather_data):
    del sample_weather_data["name"]

    with pytest.raises(ValueError, match="Invalid weather API response"):
        extract_weather_information(sample_weather_data)





from unittest.mock import patch

from services.weather_service import get_weather


@patch("services.weather_service.extract_weather_information")
@patch("services.weather_service.fetch_weather_data")
def test_get_weather(
    mock_fetch,
    mock_extract
):
    raw_data = {"name": "Kochi"}

    expected_weather = {
        "city": "Kochi",
        "temperature": 29.5,
        "humidity": 78,
        "description": "scattered clouds",
        "wind_speed": 3.5
    }

    mock_fetch.return_value = raw_data
    mock_extract.return_value = expected_weather

    result = get_weather("Kochi")

    mock_fetch.assert_called_once_with("Kochi")
    mock_extract.assert_called_once_with(raw_data)

    assert result == expected_weather


@patch("services.weather_service.fetch_weather_data")
def test_get_weather_propagates_api_error(mock_fetch):
    mock_fetch.side_effect = ValueError("API error")

    with pytest.raises(ValueError, match="API error"):
        get_weather("Kochi")


@patch("services.weather_service.extract_weather_information")
@patch("services.weather_service.fetch_weather_data")
def test_get_weather_propagates_extraction_error(
    mock_fetch,
    mock_extract
):
    mock_fetch.return_value = {"name": "Kochi"}

    mock_extract.side_effect = ValueError(
        "Invalid weather API response"
    )

    with pytest.raises(ValueError, match="Invalid weather API response"):
        get_weather("Kochi")


#=================================================================
# Exception handling test
#================================================================
@pytest.mark.parametrize(
    ("status_code", "expected_exception"),
    [
        (401, WeatherAuthenticationError),
        (404, CityNotFoundError),
        (429, RateLimitError),
        (500, WeatherServiceUnavailableError),
        (503, WeatherServiceUnavailableError),
        (400, WeatherRequestError),
        (403, WeatherRequestError),
    ],
)
@patch("services.weather_service.get_api_key")
@patch("services.weather_service.requests.get")
def test_fetch_weather_data_http_error(
    mock_get,
    mock_get_api_key,
    status_code,
    expected_exception,
):
    mock_get_api_key.return_value = "test_api_key"

    mock_response = Mock()
    mock_response.status_code = status_code
    mock_response.ok = False

    mock_get.return_value = mock_response

    with pytest.raises(expected_exception):
        fetch_weather_data("Kochi")



@patch("services.weather_service.get_api_key")
@patch("services.weather_service.requests.get")
def test_fetch_weather_data_timeout(
    mock_get,
    mock_get_api_key,
):
    mock_get_api_key.return_value = "test_api_key"

    mock_get.side_effect = requests.exceptions.Timeout(
        "Request timed out"
    )

    with pytest.raises(WeatherTimeoutError) as exc_info:
        fetch_weather_data("Kochi")

    assert isinstance(
        exc_info.value.__cause__,
        requests.exceptions.Timeout,
    )


@patch("services.weather_service.get_api_key")
@patch("services.weather_service.requests.get")
def test_fetch_weather_data_connection_error(
    mock_get,
    mock_get_api_key,
):
    mock_get_api_key.return_value = "test_api_key"

    mock_get.side_effect = requests.exceptions.ConnectionError(
        "Connection failed"
    )

    with pytest.raises(WeatherConnectionError) as exc_info:
        fetch_weather_data("Kochi")

    assert isinstance(
        exc_info.value.__cause__,
        requests.exceptions.ConnectionError,
    )