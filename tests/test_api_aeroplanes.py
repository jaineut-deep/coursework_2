from typing import Any
from unittest.mock import MagicMock, patch

from requests.exceptions import HTTPError
from requests.models import Response

import src.api_aeroplanes


def make_response(json_data: Any, status_ok: bool = True) -> MagicMock:
    r = MagicMock()
    r.raise_for_status.return_value = None if status_ok else None
    r.json.return_value = json_data
    return r


@patch("src.api_aeroplanes.get")
def test_get_aeroplanes_success(
    mock_get: MagicMock, get_country: str, get_nominatim_json: list[dict], get_opensky_json: dict
) -> None:

    mock_get.side_effect = [
        make_response(get_nominatim_json),
        make_response(get_opensky_json),
    ]

    dummy_self = type("Dummy", (), {})()
    dummy_self.openstreetmap_url = "https://nominatim.openstreetmap.org/search"
    dummy_self.opensky_url = "https://opensky-network.org/api/states/all?"
    dummy_self.aeroplanes = None

    result = src.api_aeroplanes.APIAeroplanes.get_aeroplanes(dummy_self, get_country)

    assert result == get_opensky_json
    assert dummy_self.aeroplanes == get_opensky_json

    assert mock_get.call_count == 2


@patch("src.api_aeroplanes.get")
def test_get_aeroplanes_nominatim_connection_error(mock_get: MagicMock) -> None:
    mock_get.side_effect = ConnectionError("no connection")

    dummy_self = type("Dummy", (), {})()
    dummy_self.openstreetmap_url = "https://nominatim.openstreetmap.org/search"
    dummy_self.opensky_url = "https://opensky-network.org/api/states/all?"
    dummy_self.aeroplanes = None

    result = src.api_aeroplanes.APIAeroplanes.get_aeroplanes(dummy_self, "Germany")

    assert result == "no connection"
    assert mock_get.call_count == 1


@patch("src.api_aeroplanes.get")
def test_get_aeroplanes_opensky_http_error(mock_get: MagicMock) -> None:
    resp = Response()
    resp.status_code = 500
    mock_get.side_effect = [
        make_response([{"boundingbox": ["50", "51", "30", "31"]}]),
        MagicMock(raise_for_status=MagicMock(side_effect=HTTPError("HTTP 500", response=resp))),
    ]

    dummy_self = type("Dummy", (), {})()
    dummy_self.openstreetmap_url = "https://nominatim.openstreetmap.org/search"
    dummy_self.opensky_url = "https://opensky-network.org/api/states/all?"
    dummy_self.aeroplanes = None

    result = src.api_aeroplanes.APIAeroplanes.get_aeroplanes(dummy_self, "Germany")
    assert result == "HTTP 500"
    assert mock_get.call_count == 2
