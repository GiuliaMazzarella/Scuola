"""Tests for the weather API client."""

import sys
import os
from unittest.mock import patch, MagicMock

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.api.weather_client import geocode_city, fetch_weather
from src.models.weather_data import Location


class TestGeocodeCity:
    """Tests for the geocode_city function."""

    @patch("src.api.weather_client.requests.get")
    def test_geocode_valid_city(self, mock_get: MagicMock) -> None:
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "results": [
                {
                    "name": "Rome",
                    "latitude": 41.89,
                    "longitude": 12.51,
                    "country": "Italy",
                }
            ]
        }
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        location = geocode_city("Rome")

        assert location.name == "Rome"
        assert location.latitude == 41.89
        assert location.longitude == 12.51
        assert location.country == "Italy"

    @patch("src.api.weather_client.requests.get")
    def test_geocode_unknown_city_raises(self, mock_get: MagicMock) -> None:
        mock_response = MagicMock()
        mock_response.json.return_value = {}
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        with pytest.raises(ValueError, match="not found"):
            geocode_city("Xyzzyville")


class TestFetchWeather:
    """Tests for the fetch_weather function."""

    @patch("src.api.weather_client.requests.get")
    def test_fetch_weather_returns_data(self, mock_get: MagicMock) -> None:
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "current": {
                "temperature_2m": 22.5,
                "apparent_temperature": 21.0,
                "relative_humidity_2m": 55,
                "wind_speed_10m": 12.3,
                "weather_code": 1,
            }
        }
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        location = Location(
            name="Rome", latitude=41.89, longitude=12.51, country="Italy"
        )
        weather = fetch_weather(location)

        assert weather.temperature == 22.5
        assert weather.humidity == 55
        assert weather.wind_speed == 12.3
        assert weather.weather_code == 1
