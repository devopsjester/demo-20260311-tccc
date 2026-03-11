# copilot-agent-weather-demo

A command line weather application written in Python using [Click](https://click.palletsprojects.com/).

## Prerequisites

- Python 3.7+

## Installation

1. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

2. Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Usage

Run the CLI with `python -m weather`:

### `where-is`

Display the city and state for a location.

```bash
# Use your current location (IP-based)
python -m weather where-is

# Look up a specific US ZIP code
python -m weather where-is --zipcode 10001
```

Example output:
```
Your current location is Austin, Texas.
10001 is in New York City, New York.
```

### `current`

Display the current temperature (°F) and weather conditions.

```bash
# Use your current location (IP-based)
python -m weather current

# Look up a specific US ZIP code
python -m weather current --zipcode 90210
```

Example output:
```
It is currently 72ºF, and partly cloudy in Beverly Hills, California.
```

### `forecast`

Display a multi-day weather forecast (high/low temperature and conditions).

```bash
# Use your current location (IP-based), default 5 days
python -m weather forecast

# Look up a specific US ZIP code
python -m weather forecast --zipcode 90210

# Specify the number of forecast days (1-7)
python -m weather forecast --zipcode 10001 --days 3
```

Example output:
```
Forecast for New York City, New York:

Tuesday, June 11:
  High: 75ºF, Low: 60ºF
  Conditions: Sunny

Wednesday, June 12:
  High: 72ºF, Low: 58ºF
  Conditions: Partly cloudy

Thursday, June 13:
  High: 68ºF, Low: 55ºF
  Conditions: Slight rain
```

## APIs Used

All APIs are free and require no registration or API keys:

| Purpose | API |
|---|---|
| IP geolocation (current location) | [ip-api.com](http://ip-api.com) |
| ZIP code lookup | [zippopotam.us](https://api.zippopotam.us) |
| Weather data | [open-meteo.com](https://open-meteo.com) |

## Testing

Install the development dependencies and run `pytest`:

```bash
python3 -m pip install -r dev-requirements.txt
pytest
```

## Project Structure

```
weather/
├── __init__.py
├── __main__.py   # entry point (python -m weather)
├── api.py        # API interaction logic
└── cli.py        # Click commands
tests/
├── __init__.py
└── test_forecast.py  # tests for the forecast command
requirements.txt
dev-requirements.txt
```

