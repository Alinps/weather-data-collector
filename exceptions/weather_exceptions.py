

class WeatherError(Exception):
    """Base exception for the weather application."""


class WeatherAPIError(WeatherError):
    """Base exception for weather API errors."""


class WeatherAuthenticationError(WeatherAPIError):
    """Raised when the API key is invalid or unauthorized."""


class CityNotFoundError(WeatherAPIError):
    """Raised when the requested city cannot be found."""


class RateLimitError(WeatherAPIError):
    """Raised when the API rate limit is exceeded."""

    def __init__(
        self,
        message: str,
        retry_after: str | None = None,
    ) -> None:
        super().__init__(message)
        self.retry_after = retry_after


class WeatherServiceUnavailableError(WeatherAPIError):
    """Raised when the weather API server is unavailable."""


class WeatherRequestError(WeatherAPIError):
    """Raised for other unsuccessful API requests."""


class WeatherNetworkError(WeatherError):
    """Base exception for weather network errors."""


class WeatherTimeoutError(WeatherNetworkError):
    """Raised when the weather API request times out."""


class WeatherConnectionError(WeatherNetworkError):
    """Raised when a connection to the weather API cannot be established."""