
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
