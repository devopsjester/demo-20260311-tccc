"""Tests for the forecast CLI command and get_forecast API function."""
import pytest
from click.testing import CliRunner

from weather.cli import cli


MOCK_LOCATION_IP = ("Austin", "Texas", 30.2672, -97.7431)
MOCK_LOCATION_ZIP = ("Beverly Hills", "California", 34.0901, -118.4065)

MOCK_FORECAST_DATA = [
    {"date": "2024-06-11", "high": 75, "low": 60, "condition": "sunny"},
    {"date": "2024-06-12", "high": 72, "low": 58, "condition": "partly cloudy"},
    {"date": "2024-06-13", "high": 68, "low": 55, "condition": "slight rain"},
]


@pytest.fixture()
def runner():
    return CliRunner()


class TestForecastWithZipcode:
    """Tests for `weather forecast --zipcode`."""

    def test_forecast_with_valid_zipcode(self, runner, mocker):
        """Forecast is displayed for a valid zipcode."""
        mocker.patch("weather.cli.get_location_from_zip", return_value=MOCK_LOCATION_ZIP)
        mocker.patch("weather.cli.get_forecast", return_value=MOCK_FORECAST_DATA)

        result = runner.invoke(cli, ["forecast", "--zipcode", "90210"])

        assert result.exit_code == 0
        assert "Beverly Hills, California" in result.output
        assert "High: 75ºF, Low: 60ºF" in result.output
        assert "Sunny" in result.output
        assert "Partly cloudy" in result.output

    def test_forecast_with_invalid_zipcode(self, runner, mocker):
        """Error is displayed for an invalid zipcode."""
        mocker.patch(
            "weather.cli.get_location_from_zip",
            side_effect=RuntimeError("ZIP code '00000' not found."),
        )

        result = runner.invoke(cli, ["forecast", "--zipcode", "00000"])

        assert result.exit_code == 1
        assert "Error" in result.output or "ZIP code" in result.output

    def test_forecast_calls_get_location_from_zip_with_correct_zipcode(self, runner, mocker):
        """get_location_from_zip is called with the provided zipcode."""
        mock_zip = mocker.patch(
            "weather.cli.get_location_from_zip", return_value=MOCK_LOCATION_ZIP
        )
        mocker.patch("weather.cli.get_forecast", return_value=MOCK_FORECAST_DATA)

        runner.invoke(cli, ["forecast", "--zipcode", "90210"])

        mock_zip.assert_called_once_with("90210")


class TestForecastWithoutZipcode:
    """Tests for `weather forecast` using current location."""

    def test_forecast_uses_current_location(self, runner, mocker):
        """Forecast is displayed using current IP-based location."""
        mocker.patch("weather.cli.get_location_from_ip", return_value=MOCK_LOCATION_IP)
        mocker.patch("weather.cli.get_forecast", return_value=MOCK_FORECAST_DATA)

        result = runner.invoke(cli, ["forecast"])

        assert result.exit_code == 0
        assert "Austin, Texas" in result.output

    def test_forecast_location_failure(self, runner, mocker):
        """Error is displayed when current location cannot be determined."""
        mocker.patch(
            "weather.cli.get_location_from_ip",
            side_effect=RuntimeError("Failed to determine current location: network error"),
        )

        result = runner.invoke(cli, ["forecast"])

        assert result.exit_code == 1
        assert "Error" in result.output


class TestForecastDaysOption:
    """Tests for `weather forecast --days`."""

    def test_default_days_is_five(self, runner, mocker):
        """Forecast defaults to 5 days."""
        mocker.patch("weather.cli.get_location_from_ip", return_value=MOCK_LOCATION_IP)
        mock_forecast = mocker.patch("weather.cli.get_forecast", return_value=MOCK_FORECAST_DATA)

        runner.invoke(cli, ["forecast"])

        mock_forecast.assert_called_once_with(
            MOCK_LOCATION_IP[2], MOCK_LOCATION_IP[3], days=5
        )

    def test_custom_days_value(self, runner, mocker):
        """Forecast respects the --days option."""
        mocker.patch("weather.cli.get_location_from_ip", return_value=MOCK_LOCATION_IP)
        mock_forecast = mocker.patch("weather.cli.get_forecast", return_value=MOCK_FORECAST_DATA)

        runner.invoke(cli, ["forecast", "--days", "3"])

        mock_forecast.assert_called_once_with(
            MOCK_LOCATION_IP[2], MOCK_LOCATION_IP[3], days=3
        )

    def test_days_out_of_range_too_high(self, runner, mocker):
        """Error is raised when --days exceeds the valid range."""
        mocker.patch("weather.cli.get_location_from_ip", return_value=MOCK_LOCATION_IP)

        result = runner.invoke(cli, ["forecast", "--days", "8"])

        assert result.exit_code != 0

    def test_days_out_of_range_too_low(self, runner, mocker):
        """Error is raised when --days is less than 1."""
        mocker.patch("weather.cli.get_location_from_ip", return_value=MOCK_LOCATION_IP)

        result = runner.invoke(cli, ["forecast", "--days", "0"])

        assert result.exit_code != 0

    def test_days_non_numeric(self, runner, mocker):
        """Error is raised when --days is not a number."""
        mocker.patch("weather.cli.get_location_from_ip", return_value=MOCK_LOCATION_IP)

        result = runner.invoke(cli, ["forecast", "--days", "abc"])

        assert result.exit_code != 0


class TestForecastApiFailure:
    """Tests for API failure handling in the forecast command."""

    def test_forecast_api_failure(self, runner, mocker):
        """Error is displayed when the forecast API call fails."""
        mocker.patch("weather.cli.get_location_from_ip", return_value=MOCK_LOCATION_IP)
        mocker.patch(
            "weather.cli.get_forecast",
            side_effect=RuntimeError("Failed to fetch forecast data: connection error"),
        )

        result = runner.invoke(cli, ["forecast"])

        assert result.exit_code == 1
        assert "Error" in result.output


class TestForecastOutputFormat:
    """Tests for forecast output formatting."""

    def test_output_contains_all_days(self, runner, mocker):
        """Output contains one entry per forecast day."""
        five_days = [
            {"date": f"2024-06-{11 + i}", "high": 70 + i, "low": 55 + i, "condition": "sunny"}
            for i in range(5)
        ]
        mocker.patch("weather.cli.get_location_from_ip", return_value=MOCK_LOCATION_IP)
        mocker.patch("weather.cli.get_forecast", return_value=five_days)

        result = runner.invoke(cli, ["forecast"])

        assert result.exit_code == 0
        # Each day should have a "High:" and "Low:" entry
        assert result.output.count("High:") == 5
        assert result.output.count("Low:") == 5

    def test_output_contains_conditions(self, runner, mocker):
        """Output contains weather conditions for each day."""
        mocker.patch("weather.cli.get_location_from_ip", return_value=MOCK_LOCATION_IP)
        mocker.patch("weather.cli.get_forecast", return_value=MOCK_FORECAST_DATA)

        result = runner.invoke(cli, ["forecast"])

        assert result.exit_code == 0
        assert "Conditions:" in result.output


class TestGetForecastApi:
    """Unit tests for the get_forecast function in weather/api.py."""

    def test_get_forecast_returns_list_of_dicts(self, mocker):
        """get_forecast returns a list of dicts with expected keys."""
        from weather.api import get_forecast

        mock_response = mocker.Mock()
        mock_response.json.return_value = {
            "daily": {
                "time": ["2024-06-11", "2024-06-12", "2024-06-13"],
                "temperature_2m_max": [75.4, 72.1, 68.9],
                "temperature_2m_min": [60.2, 58.7, 55.3],
                "weathercode": [0, 2, 61],
            }
        }
        mock_response.raise_for_status = mocker.Mock()
        mocker.patch("weather.api.requests.get", return_value=mock_response)

        result = get_forecast(30.27, -97.74, days=3)

        assert len(result) == 3
        assert result[0]["date"] == "2024-06-11"
        assert result[0]["high"] == 75
        assert result[0]["low"] == 60
        assert result[0]["condition"] == "clear sky"
        assert result[1]["condition"] == "partly cloudy"
        assert result[2]["condition"] == "slight rain"

    def test_get_forecast_raises_on_request_error(self, mocker):
        """get_forecast raises RuntimeError on network failure."""
        import requests as req
        from weather.api import get_forecast

        mocker.patch("weather.api.requests.get", side_effect=req.RequestException("timeout"))

        with pytest.raises(RuntimeError, match="Failed to fetch forecast data"):
            get_forecast(30.27, -97.74, days=3)

    def test_get_forecast_uses_correct_url_params(self, mocker):
        """get_forecast calls the API with the correct parameters."""
        from weather.api import get_forecast

        mock_response = mocker.Mock()
        mock_response.json.return_value = {
            "daily": {
                "time": ["2024-06-11"],
                "temperature_2m_max": [75.0],
                "temperature_2m_min": [60.0],
                "weathercode": [0],
            }
        }
        mock_response.raise_for_status = mocker.Mock()
        mock_get = mocker.patch("weather.api.requests.get", return_value=mock_response)

        get_forecast(30.27, -97.74, days=1)

        call_url = mock_get.call_args[0][0]
        assert "latitude=30.27" in call_url
        assert "longitude=-97.74" in call_url
        assert "forecast_days=1" in call_url
        assert "temperature_unit=fahrenheit" in call_url
        assert "daily=" in call_url
