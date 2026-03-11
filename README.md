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

## APIs Used

All APIs are free and require no registration or API keys:

| Purpose | API |
|---|---|
| IP geolocation (current location) | [ip-api.com](http://ip-api.com) |
| ZIP code lookup | [zippopotam.us](https://api.zippopotam.us) |
| Weather data | [open-meteo.com](https://open-meteo.com) |

## Project Structure

```
weather/
├── __init__.py
├── __main__.py   # entry point (python -m weather)
├── api.py        # API interaction logic
└── cli.py        # Click commands
requirements.txt
```

