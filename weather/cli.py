import datetime

import click

from weather.api import get_forecast, get_location_from_ip, get_location_from_zip, get_weather


@click.group()
def cli():
    """Weather CLI - get location and current weather information."""
    pass


@cli.command("where-is")
@click.option("--zipcode", default=None, help="US ZIP code to look up.")
def where_is(zipcode):
    """Display the city and state for a location."""
    try:
        if zipcode:
            city, state, _, _ = get_location_from_zip(zipcode)
            click.echo(f"{zipcode} is in {city}, {state}.")
        else:
            city, state, _, _ = get_location_from_ip()
            click.echo(f"Your current location is {city}, {state}.")
    except RuntimeError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@cli.command("current")
@click.option("--zipcode", default=None, help="US ZIP code to get weather for.")
def current(zipcode):
    """Display the current temperature and weather conditions for a location."""
    try:
        if zipcode:
            city, state, lat, lon = get_location_from_zip(zipcode)
        else:
            city, state, lat, lon = get_location_from_ip()
        temperature, condition = get_weather(lat, lon)
        click.echo(f"It is currently {temperature}ºF, and {condition} in {city}, {state}.")
    except RuntimeError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@cli.command("forecast")
@click.option("--zipcode", default=None, help="US ZIP code to get forecast for.")
@click.option(
    "--days",
    default=5,
    show_default=True,
    type=click.IntRange(1, 7),
    help="Number of days to forecast (1-7).",
)
def forecast(zipcode, days):
    """Display a multi-day weather forecast for a location."""
    try:
        if zipcode:
            city, state, lat, lon = get_location_from_zip(zipcode)
        else:
            city, state, lat, lon = get_location_from_ip()
        daily = get_forecast(lat, lon, days=days)
        click.echo(f"Forecast for {city}, {state}:\n")
        for day in daily:
            date_obj = datetime.date.fromisoformat(day["date"])
            label = date_obj.strftime("%A, %B") + f" {date_obj.day}"
            click.echo(f"{label}:")
            click.echo(f"  High: {day['high']}ºF, Low: {day['low']}ºF")
            click.echo(f"  Conditions: {day['condition'].capitalize()}")
            click.echo("")
    except RuntimeError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)
