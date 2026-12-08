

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


class WeatherServiceUnavailableError(WeatherAPIError):
    """Raised when the weather API server is unavailable."""


class WeatherRequestError(WeatherAPIError):
    """Raised for other unsuccessful API requests."""