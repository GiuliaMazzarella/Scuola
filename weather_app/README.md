# Weather App

A simple Python weather application that fetches current weather data for any city using the [Open-Meteo API](https://open-meteo.com/).

## Project Structure

```
weather_app/
├── README.md                # Project documentation
├── requirements.txt         # Python dependencies
├── .gitignore               # Git ignore rules
├── config/
│   └── settings.py          # App configuration (API URLs, defaults)
├── src/
│   ├── __init__.py
│   ├── main.py              # Entry point - handles user interaction
│   ├── api/
│   │   ├── __init__.py
│   │   └── weather_client.py  # HTTP client for Open-Meteo API
│   ├── models/
│   │   ├── __init__.py
│   │   └── weather_data.py    # Data classes for weather information
│   └── utils/
│       ├── __init__.py
│       └── formatter.py       # Output formatting utilities
└── tests/
    ├── __init__.py
    ├── test_weather_client.py # Tests for the API client
    └── test_formatter.py      # Tests for the formatter
```

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/macOS
   venv\Scripts\activate      # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:

```bash
python -m src.main
```

Enter a city name when prompted and the app will display the current weather conditions including temperature, humidity, wind speed, and a general description.

## API

This app uses the free [Open-Meteo API](https://open-meteo.com/) which does not require an API key. City coordinates are resolved via the Open-Meteo Geocoding API.

## Technologies

- Python 3.10+
- `requests` for HTTP calls
- `dataclasses` for structured data
- `pytest` for testing
