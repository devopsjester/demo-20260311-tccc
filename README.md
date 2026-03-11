# copilot-agent-weather-demo

Arrr! A command-line weather matey written in Python usin' [Click](https://click.palletsprojects.com/).

## What Ye Need Afore Sailin'

- Python 3.7+

## Hoistin' the Riggin' (Installation)

1. Create and activate a virtual environment, matey:

```bash
python3 -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

2. Install yer dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Usage

Set sail with the CLI using `python -m weather`:

### `where-is`

Show the city and state fer a location.

```bash
# Use yer current location (IP-based)
python -m weather where-is

# Look up a specific US ZIP code
python -m weather where-is --zipcode 10001
```

Sample ship's log:
```
Yer current location be Austin, Texas.
10001 be in New York City, New York.
```

### `current`

Show the current temperature (°F) and weather conditions.

```bash
# Use yer current location (IP-based)
python -m weather current

# Look up a specific US ZIP code
python -m weather current --zipcode 90210
```

Sample ship's log:
```
It be currently 72ºF, and partly cloudy in Beverly Hills, California.
```

## APIs Ye Be Usin'

All APIs be free and need no registration or API keys:

| Purpose | API |
|---|---|
| IP geolocation (current location) | [ip-api.com](http://ip-api.com) |
| ZIP code lookup | [zippopotam.us](https://api.zippopotam.us) |
| Weather data | [open-meteo.com](https://open-meteo.com) |

## Ship's Structure

```
weather/
├── __init__.py
├── __main__.py   # entry point (python -m weather)
├── api.py        # API interaction logic
└── cli.py        # Click commands
requirements.txt
```
