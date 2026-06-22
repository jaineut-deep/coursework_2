import pytest
from src.aeroplanes import Aeroplanes
from src.utils import filter_aeroplanes, get_aeroplanes_by_altitude, sort_aeroplanes_by_choice, display_aeroplanes


def test_filter_by_state(get_planes_response: dict, get_country_list: list) -> None:
    aircraft_list = Aeroplanes.cast_to_object_list(get_planes_response)
    result = filter_aeroplanes(aircraft_list, get_country_list)

    assert len(result) == 25


def test_filter_by_state_wrong(get_planes_response: dict, get_wrong_country_list: list) -> None:
    aircraft_list = Aeroplanes.cast_to_object_list(get_planes_response)

    with pytest.raises(ValueError) as exc_info:
        filter_aeroplanes(aircraft_list, get_wrong_country_list)

    assert str(exc_info.value) == "Некорректные значения названия стран"


def test_gain_planes_by_altitude(get_altitudes: list, get_planes_response: dict) -> None:
    aircraft_list = Aeroplanes.cast_to_object_list(get_planes_response)
    result = get_aeroplanes_by_altitude(aircraft_list, get_altitudes)

    state_set = set()
    for plane in result:
        state_set.add(plane.state)

    assert len(result) == 8
    assert state_set == {"Japan", "United Arab Emirates"}


def test_errors_altitude_planes(get_planes_response: dict, get_one_edge_altitude: list,
                                get_wrong_input_altitude: list) -> None:
    aircraft_list = Aeroplanes.cast_to_object_list(get_planes_response)

    with pytest.raises(ValueError) as exc_info:
        get_aeroplanes_by_altitude(aircraft_list, get_one_edge_altitude)

    assert str(exc_info.value) == "Не указан диапазон высот полета"

    with pytest.raises(ValueError) as exc_info:
        get_aeroplanes_by_altitude(aircraft_list, get_wrong_input_altitude)

    assert str(exc_info.value) == "Некорректные значения диапазона высоты"


def test_sort_planes_by_velocity(get_planes_response: dict, get_user_choice: str) -> None:
    aircraft_list = Aeroplanes.cast_to_object_list(get_planes_response)
    result = sort_aeroplanes_by_choice(aircraft_list, get_user_choice)

    velocity_list = []
    for plane in result[:5]:
        velocity_list.append(f"{plane.callsign} - {plane.velocity}")

    assert velocity_list == ["ACA68    - 300.34", "ACA60    - 275.55", "CRK630   - 273.45", "CPA870   - 271.85",
                             "CPA581   - 240.56"]


def test_sort_by_incorrect(get_planes_response: dict, get_incorrect_choice: str) -> None:
    aircraft_list = Aeroplanes.cast_to_object_list(get_planes_response)

    with pytest.raises(ValueError) as exc_info:
        sort_aeroplanes_by_choice(aircraft_list, get_incorrect_choice)

    assert str(exc_info.value) == "Неверный диапазон выбора возможных значений"


def test_display_aircraft(get_planes_response: dict) -> None:
    aircraft_list = Aeroplanes.cast_to_object_list(get_planes_response)

    planes_list = []
    for plane in display_aeroplanes(aircraft_list):
        planes_list.append(plane.callsign)

    assert planes_list[:5] == ["ANA715  ", "JAL520  ", "JJP512  ", "ANA472  ", "SFJ69   "]
