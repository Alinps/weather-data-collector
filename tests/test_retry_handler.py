from unittest.mock import Mock

import pytest

from exceptions.weather_exceptions import (
    CityNotFoundError,
    RateLimitError,
    WeatherConnectionError,
    WeatherTimeoutError,
)

from services.retry_handler import execute_with_retry



def test_execute_with_retry_succeeds_after_failures():
    operation = Mock(
        side_effect=[
            WeatherTimeoutError("Request timed out"),
            WeatherConnectionError("Connection failed"),
            {"city": "Kochi"},
        ]
    )

    sleep_mock = Mock()

    result = execute_with_retry(
        operation,
        sleep_func=sleep_mock,
    )

    assert result == {"city": "Kochi"}
    assert operation.call_count == 3

    assert [call.args[0] for call in sleep_mock.call_args_list] == [
        1.0,
        2.0,
    ]


def test_execute_with_retry_raises_after_max_retries():
    operation = Mock(
        side_effect=WeatherTimeoutError("Request timed out")
    )

    sleep_mock = Mock()

    with pytest.raises(WeatherTimeoutError):
        execute_with_retry(
            operation,
            sleep_func=sleep_mock,
        )

    assert operation.call_count == 4

    assert [call.args[0] for call in sleep_mock.call_args_list] == [
        1.0,
        2.0,
        4.0,
    ]


def test_execute_with_retry_does_not_retry_permanent_errors():
    operation = Mock(
        side_effect=CityNotFoundError("City not found")
    )

    sleep_mock = Mock()

    with pytest.raises(CityNotFoundError):
        execute_with_retry(
            operation,
            sleep_func=sleep_mock,
        )

    operation.assert_called_once()
    sleep_mock.assert_not_called()




def test_execute_with_retry_respects_retry_after():
    operation = Mock(
        side_effect=[
            RateLimitError(
                "Rate limit exceeded",
                retry_after="5",
            ),
            {"city": "Kochi"},
        ]
    )

    sleep_mock = Mock()

    result = execute_with_retry(
        operation,
        sleep_func=sleep_mock,
    )

    assert result == {"city": "Kochi"}

    sleep_mock.assert_called_once_with(5.0)