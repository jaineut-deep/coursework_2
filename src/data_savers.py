import json
import os
from json import JSONDecodeError
from typing import Any

from src.aeroplanes import Aeroplanes
from src.primary_aeroplanes import BaseJSONSaver

path_to_file = os.path.dirname(os.path.dirname(__file__)) + "/data/aeroplanes.json"


class JSONSaver(BaseJSONSaver):
    """
    Класс для представления работы с данными: для записи, получения и удаления данных о самолетах.
    """

    __data_path: str = path_to_file

    def __init__(self) -> None:
        """
        Метод для инициализации класса JSONSaver. Задает значения атрибутам экземпляра.
        """

        super().__init__()

    @classmethod
    def read_from_file(cls) -> list[dict] | Any:
        """
        Класс-метод для чтения данных из файла.
        :return: list[dict].
        """

        try:
            with open(cls.__data_path, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data
        except JSONDecodeError as err:
            return f"{err}"

    @classmethod
    def write_to_file(cls, planes: list[dict]) -> str:
        """
        Класс-метод для записи данных в файл.
        :param planes: список словарей list,
        :return: None или str.
        """

        try:
            with open(cls.__data_path, "w", encoding="utf-8") as file:
                json.dump(planes, file, indent=4, ensure_ascii=False)
                return "Запись в файл прошла успешно"
        except ValueError as err:
            return f"{err}"

    def add_aeroplane(self, plane: Aeroplanes) -> None:
        """
        Метод для добавления информации о самолетах в json-файл.
        :param plane: экземпляр класса Aeroplanes,
        :return: None.
        """

        data = JSONSaver.read_from_file()
        if data == []:
            data = [
                        {
                            "unique_id": plane.unique_id,
                            "callsign": plane.callsign,
                            "state": plane.state,
                            "velocity": plane.velocity,
                            "baro_altitude": plane.baro_altitude,
                        }
                    ]
        elif isinstance(data, list) and len(data) > 0:
            for aircraft in data:
                if plane.unique_id != aircraft["unique_id"]:
                    data.append(
                        {
                            "unique_id": plane.unique_id,
                            "callsign": plane.callsign,
                            "state": plane.state,
                            "velocity": plane.velocity,
                            "baro_altitude": plane.baro_altitude,
                        }
                    )

        JSONSaver.write_to_file(data)

    def gain_aeroplane(self, distinctive_id: str) -> Aeroplanes | None:
        """
        Метод для получения информации о самолетах из json-файла по уникальному идентификатору.
        :param distinctive_id: уникальный идентификатор в виде строки(str),
        :return: None.
        """

        data = JSONSaver.read_from_file()
        if isinstance(data, list):
            for aircraft in data:
                if aircraft.get("unique_id") == distinctive_id:
                    return Aeroplanes(**aircraft)

            raise ValueError("Самолета с таким идентификатором нет")
        else:
            raise ValueError("Не получилось извлечь данные")

    def removal_aeroplane(self, distinctive_id: str) -> None:
        """
        Метод для удаления информации о самолетах из json-файла по уникальному идентификатору.
        :param distinctive_id: уникальный идентификатор в виде строки(str),
        :return: None.
        """

        data = JSONSaver.read_from_file()
        if isinstance(data, list):
            for aircraft in data:
                if aircraft["unique_id"] == distinctive_id:
                    data.remove(aircraft)
                    JSONSaver.write_to_file(data)
                else:
                    raise ValueError("Самолета с таким идентификатором нет")
