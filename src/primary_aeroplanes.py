from abc import ABC, abstractmethod
from typing import Any


class BaseAPIAeroplanes(ABC):
    """
    Абстрактный базовый класс для представления данных о самолётах.
    """

    @abstractmethod
    def get_aeroplanes(self, country: str) -> str | None:
        """
        Абстрактный метод класса BaseAPIAeroplanes для получения самолётов с характеристиками; принимает:
        self и страну для локализации самолетов. Не возвращает никакого значения.
        """

        pass


class BaseJSONSaver(ABC):
    """
    Абстрактный базовый класс для представления изменения данных в заданном формате.
    """

    @classmethod
    @abstractmethod
    def read_from_file(cls, *args: Any, **kwargs: Any) -> list[dict] | str:
        """
        Абстрактный метод класса BaseJSONSaver для чтения данных из файла.
        :param args: любой тип (Any)
        :param kwargs: любой тип (Any)
        :return: list[dict]
        """

        pass

    @classmethod
    @abstractmethod
    def write_to_file(cls, *args: Any, **kwargs: Any) -> None | str:
        """
        Абстрактный метод класса BaseJSONSaver для записи данных в файла.
        :param args: любой тип (Any)
        :param kwargs: любой тип (Any)
        :return: None
        """

        pass
