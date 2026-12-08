import logging
import math
import time

from collections.abc import Callable
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import TypeVar

from exceptions.weather_exceptions import (
    RateLimitError,
    WeatherConnectionError,
    WeatherServiceUnavailableError,
    WeatherTimeoutError,
)


logger = logging.getLogger(__name__)

T = TypeVar("T")


RETRYABLE_EXCEPTIONS = (
    WeatherTimeoutError,
    WeatherConnectionError,
    RateLimitError,
    WeatherServiceUnavailableError,
)


def _get_retry_delay(
    error: Exception,
    attempt: int,
    initial_delay: float,
) -> float:
    """
    Calculate the delay before the next retry attempt.

    For rate-limit errors, respect the Retry-After header when available.
    Otherwise, use exponential backoff.
    """
    if isinstance(error, RateLimitError) and error.retry_after:
        try:
            retry_after = float(error.retry_after)

            if math.isfinite(retry_after) and retry_after >= 0:
                return retry_after

        except ValueError:
            try:
                retry_at = parsedate_to_datetime(error.retry_after)

                if retry_at.tzinfo is None:
                    retry_at = retry_at.replace(tzinfo=timezone.utc)

                delay = (
                    retry_at - datetime.now(timezone.utc)
                ).total_seconds()

                return max(0.0, delay)

            except (TypeError, ValueError, OverflowError):
                logger.warning(
                    "Invalid Retry-After header: %s",
                    error.retry_after,
                )

    return initial_delay * (2 ** attempt)


def execute_with_retry(
    operation: Callable[[], T],
    *,
    max_retries: int = 3,
    initial_delay: float = 1.0,
    sleep_func: Callable[[float], None] | None = None,
) -> T:
    """
    Execute an operation with exponential backoff for transient failures.
    """
    if max_retries < 0:
        raise ValueError("max_retries cannot be negative.")

    if not math.isfinite(initial_delay) or initial_delay < 0:
        raise ValueError("initial_delay must be a finite non-negative number.")

    wait = sleep_func if sleep_func is not None else time.sleep

    for attempt in range(max_retries + 1):
        try:
            return operation()

        except RETRYABLE_EXCEPTIONS as exc:
            if attempt == max_retries:
                logger.error(
                    "Operation failed after %s attempts: %s",
                    attempt + 1,
                    exc,
                )
                raise

            delay = _get_retry_delay(
                error=exc,
                attempt=attempt,
                initial_delay=initial_delay,
            )

            logger.warning(
                "Attempt %s failed: %s. Retrying in %.2f seconds.",
                attempt + 1,
                exc,
                delay,
            )

            wait(delay)

    raise RuntimeError("Unexpected retry execution state.")