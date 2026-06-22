import json
import os

from src.aeroplanes import Aeroplanes
from src.data_savers import JSONSaver

path_to_data = os.path.dirname(os.path.dirname(__file__)) + "/data/aeroplanes.json"


def test_output_read_data(get_planes_data_list: list) -> None:
    with open(path_to_data, "w", encoding="utf8") as file:
        json.dump([], file)

    with open(path_to_data, "w", encoding="utf8") as file:
        json.dump(get_planes_data_list, file, ensure_ascii=False)

    data = JSONSaver.read_from_file()
    assert data == get_planes_data_list

    with open(path_to_data, "w", encoding="utf8") as file:
        json.dump([], file)


def test_write_data(get_planes_data_list: list) -> None:
    with open(path_to_data, "w", encoding="utf8") as file:
        json.dump([], file)

    JSONSaver.write_to_file(get_planes_data_list)

    with open(path_to_data, "r", encoding="utf8") as file:
        data = json.load(file)

    assert data == get_planes_data_list

    with open(path_to_data, "w", encoding="utf8") as file:
        json.dump([], file)


def test_add_plane(get_plane_japan: Aeroplanes, get_plane_germany: Aeroplanes) -> None:
    with open(path_to_data, "w", encoding="utf8") as file:
        json.dump([], file)

    json_process = JSONSaver()
    json_process.add_aeroplane(get_plane_japan)

    with open(path_to_data, "r", encoding="utf8") as file:
        data = json.load(file)

    assert data == [
        {"unique_id": "86cfa0", "callsign": "ANA715  ", "state": "Japan", "velocity": 106.06, "baro_altitude": 1051.56}
    ]

    json_process.add_aeroplane(get_plane_germany)

    with open(path_to_data, "r", encoding="utf8") as file:
        second_data = json.load(file)

    assert second_data == [
        {
            "unique_id": "86cfa0",
            "callsign": "ANA715  ",
            "state": "Japan",
            "velocity": 106.06,
            "baro_altitude": 1051.56,
        },
        {
            "unique_id": "91dma5",
            "callsign": "DEU895  ",
            "state": "Germany",
            "velocity": 254.06,
            "baro_altitude": 8051.56,
        },
    ]

    with open(path_to_data, "w", encoding="utf8") as file:
        json.dump([], file)


def test_get_aeroplane(get_plane_japan: Aeroplanes, get_plane_germany: Aeroplanes) -> None:
    with open(path_to_data, "w", encoding="utf8") as file:
        json.dump([], file)

    json_process = JSONSaver()

    json_process.add_aeroplane(get_plane_japan)

    json_process.add_aeroplane(get_plane_germany)

    plane = json_process.gain_aeroplane("91dma5")

    assert str(plane) == "DEU895   - Germany - 254.06"

    with open(path_to_data, "w", encoding="utf8") as file:
        json.dump([], file)
