# Weather Data Collector

A Python automation application that retrieves current weather information for multiple cities using the [OpenWeatherMap API](https://openweathermap.org/api).

The application accepts city names through manual input or a CSV file, collects weather information, displays a formatted terminal report, and exports successful results into timestamped CSV files.

## Features

- **Multiple city input:** Enter multiple city names manually.
- **CSV input:** Read city names from an external CSV file.
- **Weather API integration:** Retrieve current weather information using OpenWeatherMap.
- **Weather report:** Display collected weather information in a formatted terminal report.
- **CSV export:** Export successful weather records into timestamped CSV files.
- **Error handling:** Handle invalid cities, HTTP errors, network failures and API unavailability.
- **Retry mechanism:** Automatically retry selected temporary failures using exponential backoff.
- **Partial success:** Continue collecting weather information even when individual city requests fail.
- **Input validation:** Validate city input and weather records before processing or exporting.
- **Automated testing:** Verify application functionality using pytest.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Application development |
| Requests | HTTP communication with the weather API |
| OpenWeatherMap API | Current weather data |
| python-dotenv | Environment variable management |
| CSV | Reading city input and exporting weather reports |
| pathlib | Filesystem and path management |
| Logging | Application logging |
| pytest | Automated testing |
| Git | Version control |

## Project Structure

```text
weather-data-collector/
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── exceptions/
│   ├── __init__.py
│   └── weather_exceptions.py
│
├── services/
│   ├── __init__.py
│   ├── weather_service.py
│   ├── retry_handler.py
│   ├── weather_collection_service.py
│   ├── report_service.py
│   └── csv_export_service.py
│
├── utils/
│   ├── __init__.py
│   └── input_handler.py
│
├── data/
│   ├── input/
│   └── output/
│
├── logs/
│
├── tests/
│   ├── __init__.py
│   └── ...
│
├── .env
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Application entry point and orchestration |
| `config/settings.py` | Load application configuration and API credentials |
| `exceptions/weather_exceptions.py` | Define custom weather-related exceptions |
| `utils/input_handler.py` | Handle manual input, CSV input and city normalization |
| `services/weather_service.py` | Communicate with the weather API and extract weather information |
| `services/retry_handler.py` | Implement retry handling and exponential backoff |
| `services/weather_collection_service.py` | Collect weather information for multiple cities and handle partial success |
| `services/report_service.py` | Format and display terminal weather reports |
| `services/csv_export_service.py` | Validate and export weather records into CSV files |

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate into the project directory:

```bash
cd weather-data-collector
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate the environment on Linux:

```bash
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Configuration

The application requires an OpenWeatherMap API key.

### 1. Obtain an API key

Register at [OpenWeatherMap](https://openweathermap.org/) and obtain an API key.

### 2. Configure environment variables

Create a `.env` file in the project root directory.

Add the following configuration:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

The application loads the API key using `python-dotenv`.

**Security:** Never commit your actual `.env` file or expose your API credentials. The `.env` file should remain excluded through `.gitignore`.

Use `.env.example` as a reference for the required configuration.

## Usage

Start the application:

```bash
python main.py
```

The application prompts you to choose an input method.

### 1. Manual City Input

Select the manual input option and enter multiple city names separated by commas.

Example:

```text
Enter city names: Kochi, Bengaluru, Chennai, Mumbai
```

The application normalizes the input and removes empty entries and duplicate city names.

### 2. CSV City Input

Select the CSV input option and provide the path to your input file.

Example CSV file:

**cities.csv**

```csv
city
Kochi
Bengaluru
Chennai
Mumbai
```

The CSV file must contain a column named `city`.

Example input path:

```text
data/input/cities.csv
```

## Weather Information

For each successfully retrieved city, the application extracts:

| Field | Description |
|---|---|
| City | City name |
| Temperature | Current temperature in Celsius |
| Humidity | Relative humidity percentage |
| Description | Weather condition description |
| Wind Speed | Wind speed returned by the API |

The application requests weather information using metric units.

## Error Handling and Retry Mechanism

The application uses custom exceptions to classify weather-related failures.

It handles:

- Invalid city names.
- API authentication failures.
- API rate limits.
- Weather service unavailability.
- Network connection failures.
- Request timeouts.
- Other HTTP errors.

### Retry Strategy

Temporary failures, such as network errors, rate limits and service unavailability, are handled using exponential backoff.

The retry mechanism increases the waiting time between attempts and respects the API's `Retry-After` header when applicable.

Permanent failures are not unnecessarily retried.

### Partial Success

When collecting weather information for multiple cities, a failure for one city does not automatically stop the remaining requests.

Successful results are displayed and exported, while failed requests are included in the terminal report.

## CSV Report Generation

After collecting weather information, the application automatically exports successful records into a CSV file.

Generated reports are stored in:

```text
data/output/
```

Example generated filename:

```text
weather_report_20261208_103000.csv
```

The exported CSV contains:

```csv
city,temperature,humidity,description,wind_speed
Kochi,29.5,78,light rain,3.5
Bengaluru,24.2,65,scattered clouds,2.8
```

The application uses timestamped filenames and avoids overwriting existing reports.

Only successfully collected weather records are exported.

## Testing

The project uses pytest for automated testing.

Run the complete test suite:

```bash
pytest -v
```

Run tests for an individual module:

```bash
pytest -v tests/test_weather_service.py
```

Use the appropriate test filename for the module you want to verify.

The tests cover application functionality, input validation, API behaviour, exception handling, retry logic, report formatting and CSV export.

## Execution Flow

```text
Start Application
       |
       v
Select Input Method
       |
       v
Read and Normalize Cities
       |
       v
Collect Weather Information
       |
       v
Handle API Errors and Retries
       |
       v
Separate Successful and Failed Results
       |
       v
Display Terminal Weather Report
       |
       v
Export Successful Results to CSV
       |
       v
Application Completed
```

## License

This project is developed and distributed for **educational and learning purposes only**.

Permission is granted to view, study, and modify the source code for personal learning, experimentation, and educational activities.

- Commercial use or redistribution for commercial purposes is not permitted without prior written permission from the project owner.
- The project is provided "as is", without any warranty or guarantee.
- The project owner is not responsible for any damages resulting from the use of this software.
- Third-party libraries and services remain subject to their respective licenses and terms of service.

For permissions beyond educational use, please contact the project owner.