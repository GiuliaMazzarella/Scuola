"""Data classes for weather information."""

from dataclasses import dataclass


@dataclass
class Location:
    """Represents a geographic location."""

    name: str
    latitude: float
    longitude: float
    country: str


@dataclass
class WeatherData:
    """Holds current weather conditions for a location."""

    location: Location
    temperature: float
    apparent_temperature: float
    humidity: int
    wind_speed: float
    weather_code: int
