from typing import Any, Generator

from src.aeroplanes import Aeroplanes


def filter_aeroplanes(aeroplanes: list["Aeroplanes"], countries_list: list[str]) -> list["Aeroplanes"] | None:
    """
    Функция принимает списки данных о самолетах и названия стран и фильтрует данные самолетов по стране регистрации.
    :param aeroplanes: список объектов Aeroplanes.
    :param countries_list: список строк(str) названий стран.
    :return: список объектов Aeroplanes или None.
    """

    if not countries_list:
        return aeroplanes

    for country in countries_list:
        if not country.isalpha():
            raise ValueError("Некорректные значения названия стран")
    aeroplanes_by_country = []
    state_set = set()
    for plane in aeroplanes:
        state_set.add(plane.state)
    for country in countries_list:
        for aeroplane in aeroplanes:
            if country in state_set and aeroplane.state == country:
                aeroplanes_by_country.append(aeroplane)

    return aeroplanes_by_country


def get_aeroplanes_by_altitude(
    aero_planes: list["Aeroplanes"], altitude_range: list[str]
) -> list["Aeroplanes"] | None:
    """
    Функция принимает списки данных о самолетах и список границ диапазона высот полета. Отбирает самолеты, которые
    находятся в указанном диапазоне высоты.
    :param aero_planes: список объектов Aeroplanes.
    :param altitude_range: список строк(str) границ диапазона высоты.
    :return: список объектов Aeroplanes.
    """

    if not altitude_range:
        return aero_planes

    if len(altitude_range) != 2:
        raise ValueError("Не указан диапазон высот полета")

    for edge in altitude_range:
        if not edge.isdigit():
            raise ValueError("Некорректные значения диапазона высоты")

    low_edge = min(float(altitude_range[0]), float(altitude_range[1]))
    high_edge = max(float(altitude_range[0]), float(altitude_range[1]))
    ranged_planes = []
    for plane in aero_planes:
        if low_edge <= plane.baro_altitude <= high_edge:
            ranged_planes.append(plane)

    return ranged_planes


def sort_aeroplanes_by_choice(aeroplanes_list: list["Aeroplanes"], user_choice: str) -> list["Aeroplanes"]:
    """
    Функция принимает список самолетов и сортирует его либо по скорости, либо по высоте полета.
    :param aeroplanes_list: список объектов Aeroplanes,
    :param user_choice: целое число в виде строки,
    :return: список объектов Aeroplanes.
    """

    if user_choice == "1":
        return Aeroplanes.sort_by_velocity(aeroplanes_list)
    elif user_choice == "2":
        return Aeroplanes.sort_by_altitude(aeroplanes_list)
    else:
        raise ValueError("Неверный диапазон выбора возможных значений")


def display_aeroplanes(aircraft_list: list["Aeroplanes"]) -> Generator[Aeroplanes, Any, None]:
    """
    Функция принимает список самолетов и отображает данные по ним.
    :param aircraft_list: список объектов класса Aeroplanes
    :return: список данных по самолетам в виде строки (str)
    """

    if aircraft_list:
        planes_gen = (x for x in aircraft_list)
        for plane in planes_gen:
            yield plane
    else:
        raise ValueError("Данные по самолётам не предоставлены")
