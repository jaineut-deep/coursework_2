import pytest

from src.aeroplanes import Aeroplanes


def test_get_aeroplanes_init(get_plane_japan: Aeroplanes) -> None:
    assert get_plane_japan.unique_id == "86cfa0"
    assert get_plane_japan.callsign == "ANA715  "
    assert get_plane_japan.state == "Japan"
    assert get_plane_japan.velocity == 106.06
    assert get_plane_japan.baro_altitude == 1051.56


def test_cast_to_list(get_planes_response: dict, get_planes_response_empty: dict) -> None:
    planes_list = Aeroplanes.cast_to_object_list(get_planes_response)
    if planes_list:
        assert len(planes_list) == 34

    with pytest.raises(ValueError) as exc_info:
        Aeroplanes.cast_to_object_list(get_planes_response_empty)

    assert str(exc_info.value) == "Данные по самолётам не предоставлены"


def test_sort_planes_by_altitude(get_planes_response_obj: list["Aeroplanes"]) -> None:

    sorted_planes_list = Aeroplanes.sort_by_altitude(get_planes_response_obj)
    chosen_callsign_planes = []
    for plane in sorted_planes_list[:10]:
        chosen_callsign_planes.append(plane.callsign)

    assert chosen_callsign_planes == [
        "DAL281  ",
        "JAL2506 ",
        "UAL7    ",
        "JJP984  ",
        "CPA581  ",
        "PAC958  ",
        "UAL873  ",
        "ACA68   ",
        "ACA60   ",
        "CRK691  ",
    ]


def test_sort_planes_by_velocity(get_planes_response_obj: list["Aeroplanes"]) -> None:

    sorted_planes_list = Aeroplanes.sort_by_velocity(get_planes_response_obj)
    chosen_callsign_planes = []
    for plane in sorted_planes_list[:10]:
        chosen_callsign_planes.append(plane.callsign)

    assert chosen_callsign_planes == [
        "ACA68   ",
        "ACA60   ",
        "CRK630  ",
        "CPA870  ",
        "CPA581  ",
        "JAL190  ",
        "CPA418  ",
        "CSH896  ",
        "JJP512  ",
        "JAL329  ",
    ]
