
# Weather Data Collector

## Problem Statement

A Python automation application that collects
current weather information for multiple cities
using the OpenWeatherMap API.

The application generates readable weather
reports and exports collected information into CSV.

## Features

- Accept multiple city names manually.
- Read city names from CSV files.
- Retrieve current weather information.
- Display weather reports.
- Export weather information to CSV.
- Handle invalid cities and API failures.
- Implement retry mechanisms for temporary failures.

## Technologies

- Python
- Requests
- OpenWeatherMap API
- python-dotenv
- pytest
- Git

## Project Structure

See the project directory structure.

## Installation

Clone the repository:

    git clone YOUR_REPOSITORY_URL

Navigate into the project:

    cd weather-data-collector

Create a virtual environment:

    python3 -m venv .venv

Activate it:

    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

## Configuration

Create a `.env` file in the project root.

Add your OpenWeatherMap API key:

    OPENWEATHER_API_KEY=your_api_key_here

Never commit your actual API key.

## Usage

Run the application:

    python main.py

## Testing

Run tests using:

    pytest -v

## License

To be decided.
