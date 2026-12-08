
import os

from dotenv import load_dotenv


# Load environment variables from the project root .env file.
load_dotenv()


def get_api_key() -> str:
    """
    Retrieve and validate the OpenWeatherMap API key.

    Returns:
        The configured API key.

    Raises:
        ValueError: If the API key is missing or empty.
    """
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key or not api_key.strip():
        raise ValueError(
            "OPENWEATHER_API_KEY is not configured. "
            "Please add it to the .env file."
        )

    return api_key.strip()
