"""Output formatting utilities for weather data."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from config.settings import WMO_CODES
from src.models.weather_data import WeatherData


def get_weather_description(code: int) -> str:
    """Convert a WMO weather code to a human-readable description.

    Args:
        code: WMO weather interpretation code.

    Returns:
        A string description of the weather condition.
    """
    return WMO_CODES.get(code, "Unknown")


def get_weather_icon(code: int) -> str:
    """Return a simple text icon based on the WMO weather code.

    Args:
        code: WMO weather interpretation code.

    Returns:
        A text-based weather icon.
    """
    if code == 0:
        return "[Sunny]"
    elif code in (1, 2, 3):
        return "[Cloudy]"
    elif code in (45, 48):
        return "[Fog]"
    elif code in (51, 53, 55, 61, 63, 65, 80, 81, 82):
        return "[Rain]"
    elif code in (71, 73, 75):
        return "[Snow]"
    elif code in (95, 96, 99):
        return "[Storm]"
    return "[--]"


def format_weather_output(weather: WeatherData) -> str:
    """Format weather data into a user-friendly string.

    Args:
        weather: A WeatherData object to format.

    Returns:
        A formatted multi-line string ready for display.
    """
    icon = get_weather_icon(weather.weather_code)
    description = get_weather_description(weather.weather_code)
    separator = "-" * 40

    lines = [
        separator,
        f"  Weather for {weather.location.name}, {weather.location.country}",
        separator,
        f"  Condition:    {icon} {description}",
        f"  Temperature:  {weather.temperature} C",
        f"  Feels like:   {weather.apparent_temperature} C",
        f"  Humidity:     {weather.humidity}%",
        f"  Wind speed:   {weather.wind_speed} km/h",
        separator,
    ]
    return "\n".join(lines)
