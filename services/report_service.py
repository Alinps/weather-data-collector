
from typing import Any


def _format_weather_table(
    weather_results: list[dict[str, Any]],
) -> str:
    """
    Format successful weather records as a terminal table.
    """
    if not weather_results:
        return "No successful weather records available."

    headers = [
        "City",
        "Temperature (C)",
        "Humidity (%)",
        "Description",
        "Wind (m/s)",
    ]

    rows = [
        [
            str(weather["city"]),
            f"{weather['temperature']:.1f}",
            str(weather["humidity"]),
            str(weather["description"]),
            f"{weather['wind_speed']:.1f}",
        ]
        for weather in weather_results
    ]

    column_widths = [
        max(len(header), *(len(row[index]) for row in rows))
        for index, header in enumerate(headers)
    ]

    separator = "+-" + "-+-".join(
        "-" * width for width in column_widths
    ) + "-+"

    def format_row(values: list[str]) -> str:
        return "| " + " | ".join(
            value.ljust(column_widths[index])
            for index, value in enumerate(values)
        ) + " |"

    table_lines = [
        separator,
        format_row(headers),
        separator,
    ]

    table_lines.extend(format_row(row) for row in rows)
    table_lines.append(separator)

    return "\n".join(table_lines)


def display_weather_report(
    successful_results: list[dict[str, Any]],
    failed_results: list[dict[str, Any]],
) -> None:
    """
    Display successful weather records, failures and summary.
    """
    total_cities = len(successful_results) + len(failed_results)

    print("\n" + "=" * 75)
    print("WEATHER COLLECTION REPORT".center(75))
    print("=" * 75)

    print("\nSUCCESSFUL WEATHER RESULTS")
    print("-" * 75)

    print(_format_weather_table(successful_results))

    print("\nFAILED CITY REQUESTS")
    print("-" * 75)

    if failed_results:
        for failure in failed_results:
            print(f"City: {failure['city']}")
            print(f"Reason: {failure['error']}")
            print("-" * 75)
    else:
        print("No failed requests.")

    print("\nCOLLECTION SUMMARY")
    print("-" * 75)
    print(f"Total cities processed : {total_cities}")
    print(f"Successful requests    : {len(successful_results)}")
    print(f"Failed requests        : {len(failed_results)}")
    print("=" * 75)
