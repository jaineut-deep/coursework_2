from abc import ABC, abstractmethod
from src.aeroplanes import Aeroplanes


class BaseAPIAeroplanes(ABC):
    """
    Абстрактный базовый класс для представления данных о самолётах.
    """

    @abstractmethod
    def get_aeroplanes(self, country: str) -> None:
        """
        Метод для получения самолётов с характеристиками, принимает: self и страну для локализации самолетов.
        Не возвращает никакого значения.
        """

        pass


class BaseJSONSaver(ABC):
    """
    Абстрактный базовый класс для представления изменения данных в заданном формате.
    """

    @abstractmethod
    def add_aeroplane(self, plane: Aeroplanes) -> None:
        """
        Метод для добавления информации о самолетах в json-файл.
        :param plane: экземпляр класса Aeroplanes,
        :return: None.
        """

        pass

    @abstractmethod
    def gain_aeroplane(self, distinctive_id: str) -> None:
        """
        Метод для получения информации о самолетах из json-файла по уникальному идентификатору.
        :param distinctive_id: уникальный идентификатор в виде строки(str),
        :return: None.
        """

        pass

    @abstractmethod
    def removal_aeroplane(self, distinctive_id: str) -> None:
        """
        Метод для удаления информации о самолетах из json-файла по уникальному идентификатору.
        :param distinctive_id: уникальный идентификатор в виде строки(str),
        :return: None.
        """

        pass

