import click

from weather.api import get_location_from_ip, get_location_from_zip, get_weather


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
