class Aeroplanes:
    """Класс для представления выборки данных о самолётах"""

    __aeroplanes_list: list["Aeroplanes"] = []

    def __init__(self, unique_id: str, callsign: str, state: str, velocity: float, baro_altitude: float):
        """Метод для инициализации экземпляра класса Aeroplanes. Задает значения атрибутам экземпляра"""

        self.__unique_id = unique_id
        self.callsign = callsign
        self.state = state
        self.velocity = velocity
        self.baro_altitude = baro_altitude

        for obj in self.__aeroplanes_list:
            if self.__unique_id != obj.__unique_id:
                self.__aeroplanes_list.append(self)

    def __str__(self) -> str:
        """Магический метод, возвращающий строковое отображене объекта класса Aeroplanes"""

        return f"{self.callsign} - {self.state} - {self.velocity}"

    @classmethod
    def cast_to_object_list(cls, aeroplanes: dict) -> list["Aeroplanes"] | None:
        """
        Класс-метод принимает класс и данные по самолётам и задает значение классового атрибута aeroplanes_list из
        объектов класса Aeroplanes.
        :param aeroplanes: данные по самолётам в пространстве отдельной страны в виде словаря.
        :return: список объектов Aeroplanes или None.
        """

        planes_list = aeroplanes.get("states", [])
        unique_id_list = [x.unique_id for x in cls.__aeroplanes_list]
        if len(planes_list) > 0:
            for plane in planes_list:
                if plane[0] not in unique_id_list:
                    cls.__aeroplanes_list.append(Aeroplanes(plane[0], plane[1], plane[2], plane[9], plane[7]))
            return cls.__aeroplanes_list
        else:
            raise ValueError("Данные по самолётам не предоставлены")

    @classmethod
    def sort_by_altitude(cls, aeroplanes: list["Aeroplanes"]) -> list["Aeroplanes"]:
        """
        Класс-метод принимает класс и список самолетов. Сортирует список самолетов по высоте полета.
        :param aeroplanes: список объектов Aeroplanes,
        :return: список объектов Aeroplanes.
        """

        aeroplanes_non_none = [x for x in aeroplanes if x.baro_altitude is not None]
        aeroplanes_none = [x for x in aeroplanes if x.baro_altitude is None]
        sorted_non_none_planes = sorted(aeroplanes_non_none, key=lambda x: x.baro_altitude, reverse=True)

        return sorted_non_none_planes + aeroplanes_none

    @classmethod
    def sort_by_velocity(cls, aeroplanes: list["Aeroplanes"]) -> list["Aeroplanes"]:
        """
        Класс-метод принимает класс и список самолетов. Сортирует список самолетов по скорости полета.
        :param aeroplanes: список объектов Aeroplanes,
        :return: список объектов Aeroplanes.
        """

        sorted_planes = sorted(aeroplanes, key=lambda x: x.velocity, reverse=True)

        return sorted_planes

    @property
    def unique_id(self) -> str:
        """Геттер возвращает значение приватного атрибута уникального идентификатора"""

        return self.__unique_id
