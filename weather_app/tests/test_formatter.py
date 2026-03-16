"""Tests for the output formatter."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.models.weather_data import WeatherData, Location
from src.utils.formatter import (
    get_weather_description,
    get_weather_icon,
    format_weather_output,
)


class TestGetWeatherDescription:
    """Tests for the get_weather_description function."""

    def test_clear_sky(self) -> None:
        assert get_weather_description(0) == "Clear sky"

    def test_heavy_rain(self) -> None:
        assert get_weather_description(65) == "Heavy rain"

    def test_unknown_code(self) -> None:
        assert get_weather_description(999) == "Unknown"


class TestGetWeatherIcon:
    """Tests for the get_weather_icon function."""

    def test_sunny(self) -> None:
        assert get_weather_icon(0) == "[Sunny]"

    def test_rain(self) -> None:
        assert get_weather_icon(63) == "[Rain]"

    def test_snow(self) -> None:
        assert get_weather_icon(73) == "[Snow]"

    def test_unknown(self) -> None:
        assert get_weather_icon(999) == "[--]"


class TestFormatWeatherOutput:
    """Tests for the format_weather_output function."""

    def test_contains_city_name(self) -> None:
        location = Location(
            name="Milan", latitude=45.46, longitude=9.19, country="Italy"
        )
        weather = WeatherData(
            location=location,
            temperature=18.0,
            apparent_temperature=17.0,
            humidity=60,
            wind_speed=8.5,
            weather_code=2,
        )
        output = format_weather_output(weather)

        assert "Milan" in output
        assert "Italy" in output
        assert "18.0" in output
        assert "60%" in output
        assert "8.5" in output
