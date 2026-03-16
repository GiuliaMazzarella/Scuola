"""Entry point for the Weather App. Handles user interaction."""

import sys
import os

# Ensure project root is on the path so config and src are importable
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.api.weather_client import geocode_city, fetch_weather
from src.utils.formatter import format_weather_output


def main() -> None:
    """Run the weather app interactive loop."""
    print("========================================")
    print("       Welcome to the Weather App")
    print("========================================")
    print("Type 'quit' to exit.\n")

    while True:
        city = input("Enter a city name: ").strip()

        if not city:
            print("Please enter a valid city name.\n")
            continue

        if city.lower() == "quit":
            print("Goodbye!")
            break

        try:
            location = geocode_city(city)
            weather = fetch_weather(location)
            print(format_weather_output(weather))
        except ValueError as e:
            print(f"Error: {e}\n")
        except Exception as e:
            print(f"An unexpected error occurred: {e}\n")

        print()


if __name__ == "__main__":
    main()
