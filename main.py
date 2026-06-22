from src.aeroplanes import Aeroplanes
from src.api_aeroplanes import APIAeroplanes
from src.utils import display_aeroplanes, filter_aeroplanes, get_aeroplanes_by_altitude, sort_aeroplanes_by_choice


def user_interaction() -> str | None:
    """
    Функция для взаимодействия с пользователем для выбора региона и сортировки данных по самолетам.
    """

    country = input("Введите название страны: ")
    top_n = int(input("Введите количество самолетов для вывода в топ N: "))
    filter_words = input(
        "Введите названия стран для фильтрации по стране регистрации\n\n"
        "(через пробел, или нажмите 'Enter' для пропуска): "
    ).split()
    altitude_range = input("Введите диапазон высот полета(например: 100000 - 150000): ")
    altitude_range_list = list(map(lambda x: x.strip(), altitude_range.split("-")))
    filtration_criteria = input("Способ сортировки -\n\n- 1) По скорости полета   2) По высоте полета\n\n(1 или 2): ")

    api = APIAeroplanes()
    api.get_aeroplanes(country)
    aeroplanes = api.aeroplanes
    if aeroplanes:
        aeroplanes_list = Aeroplanes.cast_to_object_list(aeroplanes)

        planes_filtered_by_country = filter_aeroplanes(aeroplanes_list, filter_words)
        ranged_aeroplanes = get_aeroplanes_by_altitude(planes_filtered_by_country, altitude_range_list)

        sorted_airplanes = sort_aeroplanes_by_choice(ranged_aeroplanes, filtration_criteria)
        top_aeroplanes = sorted_airplanes[:top_n]

        for plane in display_aeroplanes(top_aeroplanes):
            print(plane)

    return None


if __name__ == "__main__":
    print(user_interaction())
