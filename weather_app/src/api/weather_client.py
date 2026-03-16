"""HTTP client for the Open-Meteo weather API."""

import requests

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from config.settings import GEOCODING_URL, WEATHER_URL, WEATHER_VARIABLES
from src.models.weather_data import WeatherData, Location


def geocode_city(city_name: str) -> Location:
    """Resolve a city name to geographic coordinates using the Open-Meteo Geocoding API.

    Args:
        city_name: Name of the city to look up.

    Returns:
        A Location object with name, latitude, longitude, and country.

    Raises:
        ValueError: If the city cannot be found.
        requests.RequestException: On network errors.
    """
    params = {"name": city_name, "count": 1, "language": "en", "format": "json"}
    response = requests.get(GEOCODING_URL, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()
    if "results" not in data or len(data["results"]) == 0:
        raise ValueError(f"City '{city_name}' not found. Please check the spelling.")

    result = data["results"][0]
    return Location(
        name=result.get("name", city_name),
        latitude=result["latitude"],
        longitude=result["longitude"],
        country=result.get("country", "Unknown"),
    )


def fetch_weather(location: Location) -> WeatherData:
    """Fetch current weather data for the given location.

    Args:
        location: A Location object with coordinates.

    Returns:
        A WeatherData object containing the current conditions.

    Raises:
        requests.RequestException: On network errors.
        KeyError: If the API response format is unexpected.
    """
    params = {
        "latitude": location.latitude,
        "longitude": location.longitude,
        "current": ",".join(WEATHER_VARIABLES),
    }
    response = requests.get(WEATHER_URL, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()
    current = data["current"]

    return WeatherData(
        location=location,
        temperature=current["temperature_2m"],
        apparent_temperature=current["apparent_temperature"],
        humidity=current["relative_humidity_2m"],
        wind_speed=current["wind_speed_10m"],
        weather_code=current["weather_code"],
    )
