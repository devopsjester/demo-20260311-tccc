import requests

WMO_CODES = {
    0: "clear sky",
    1: "mainly clear",
    2: "partly cloudy",
    3: "overcast",
    45: "foggy",
    48: "icy fog",
    51: "light drizzle",
    53: "moderate drizzle",
    55: "dense drizzle",
    61: "slight rain",
    63: "moderate rain",
    65: "heavy rain",
    71: "slight snow",
    73: "moderate snow",
    75: "heavy snow",
    77: "snow grains",
    80: "slight rain showers",
    81: "moderate rain showers",
    82: "violent rain showers",
    85: "slight snow showers",
    86: "heavy snow showers",
    95: "thunderstorm",
    96: "thunderstorm with slight hail",
    99: "thunderstorm with heavy hail",
}


def get_location_from_ip():
    """Return (city, state, latitude, longitude) based on the current public IP."""
    try:
        resp = requests.get("http://ip-api.com/json/", timeout=10)
        resp.raise_for_status()
        data = resp.json()
        if data.get("status") != "success":
            raise RuntimeError(f"IP geolocation failed: {data.get('message', 'unknown error')}")
        return data["city"], data["regionName"], float(data["lat"]), float(data["lon"])
    except requests.RequestException as e:
        raise RuntimeError(f"Failed to determine current location: {e}")


def get_location_from_zip(zipcode):
    """Return (city, state, latitude, longitude) for a US ZIP code."""
    try:
        resp = requests.get(f"https://api.zippopotam.us/us/{zipcode}", timeout=10)
        if resp.status_code == 404:
            raise RuntimeError(f"ZIP code '{zipcode}' not found.")
        resp.raise_for_status()
        data = resp.json()
        place = data["places"][0]
        city = place["place name"]
        state = place["state"]
        lat = float(place["latitude"])
        lon = float(place["longitude"])
        return city, state, lat, lon
    except requests.RequestException as e:
        raise RuntimeError(f"Failed to look up ZIP code: {e}")


def get_weather(lat, lon):
    """Return (temperature_fahrenheit, condition_string) for the given coordinates."""
    try:
        url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}"
            "&current=temperature_2m,weathercode"
            "&temperature_unit=fahrenheit"
        )
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        current = data["current"]
        temperature = round(current["temperature_2m"])
        condition = WMO_CODES.get(current["weathercode"], "unknown conditions")
        return temperature, condition
    except requests.RequestException as e:
        raise RuntimeError(f"Failed to fetch weather data: {e}")


def get_forecast(lat, lon, days=5):
    """Return a list of daily forecast dicts for the given coordinates.

    Each dict contains:
        - date (str): ISO date string, e.g. "2024-06-11"
        - high (int): High temperature in Fahrenheit
        - low (int): Low temperature in Fahrenheit
        - condition (str): Weather condition description

    Args:
        lat (float): Latitude of the location.
        lon (float): Longitude of the location.
        days (int): Number of forecast days (1-7). Defaults to 5.

    Returns:
        list[dict]: A list of daily forecast dictionaries.

    Raises:
        RuntimeError: If the API request fails.
    """
    try:
        url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}"
            "&daily=temperature_2m_max,temperature_2m_min,weathercode"
            "&temperature_unit=fahrenheit"
            "&timezone=auto"
            f"&forecast_days={days}"
        )
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        daily = data["daily"]
        forecast = []
        for date, high, low, code in zip(
            daily["time"],
            daily["temperature_2m_max"],
            daily["temperature_2m_min"],
            daily["weathercode"],
        ):
            forecast.append(
                {
                    "date": date,
                    "high": round(high),
                    "low": round(low),
                    "condition": WMO_CODES.get(code, "unknown conditions"),
                }
            )
        return forecast
    except requests.RequestException as e:
        raise RuntimeError(f"Failed to fetch forecast data: {e}")
