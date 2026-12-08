import csv
from pathlib import Path



def normalize_city_names(city_names: list[str]) -> list[str]:
    """
    Normalize city names by removing whitespace,
    empty values, and case-insensitive duplicates.

    Args:
        city_names: List of city names.

    Returns:
        List of normalized, unique city names.
    """
    normalized_cities = []
    seen_cities = set()

    for city in city_names:
        cleaned_city = city.strip()

        if not cleaned_city:
            continue

        city_key = cleaned_city.casefold()

        if city_key not in seen_cities:
            normalized_cities.append(cleaned_city)
            seen_cities.add(city_key)

    return normalized_cities








def get_manual_city_input() -> list[str]:
    """
    Get multiple city names from the user.

    Returns:
        List of normalized city names.
    """
    user_input = input(
        "Enter city names separated by commas: "
    )

    city_names = user_input.split(",")

    return normalize_city_names(city_names)




def read_cities_from_csv(file_path: Path) -> list[str]:
    """
    Read city names from a CSV file.

    Args:
        file_path: Path to the CSV file.

    Returns:
        List of normalized city names.

    Raises:
        FileNotFoundError: If the CSV file does not exist.
        ValueError: If the CSV file does not contain
                    the required city column.
    """
    if not file_path.is_file():
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )

    with file_path.open(
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as csv_file:

        reader = csv.DictReader(csv_file)

        if reader.fieldnames is None:
            raise ValueError("CSV file is empty.")

        if "city" not in reader.fieldnames:
            raise ValueError(
                "CSV file must contain a 'city' column."
            )

        city_names = [
            row["city"]
            for row in reader
            if row.get("city") is not None
        ]

    return normalize_city_names(city_names)





def get_city_input() -> list[str]:
    """
    Allow the user to select manual or CSV city input.

    Raises:
        ValueError: If the selected input method is invalid.
    """
    print("\nSelect input method:")
    print("1. Enter cities manually")
    print("2. Read cities from CSV")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        return get_manual_city_input()

    if choice == "2":
        file_path = input("Enter CSV file path: ").strip()

        if not file_path:
            raise ValueError("CSV file path cannot be empty.")

        return read_cities_from_csv(Path(file_path))

    raise ValueError(
        "Invalid choice. Please select 1 or 2."
    )
