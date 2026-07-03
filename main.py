import os.path

from src.fly_info import Aircraft, CoordinateCountry
from src.json_saver import JsonSave
from src.plane import PlaneInfo
from src.recording_to_class_plane import recording_plane


def user_interface() -> str:
    # Запрашивает по какой стране получать координаты
    while True:
        try:
            country = input("Введите название страны: ").title()
            time_list = country.split()
            if all(row.isalpha() for row in time_list):
                country = " ".join(time_list)
            else:
                raise ValueError
        except ValueError as e:
            print(f"Только буквенные значения {e}")
        else:
            break

    # Запрашивает количество вывода в топ самолетов
    while True:
        try:
            top_n = int(input("Введите количество самолетов для вывода в топ N: "))
        except ValueError:
            print("Ошибка ввода, только числа")
        else:
            break

    # Запрашивает у пользователя высоту от которой сортировать самолеты
    while True:
        try:
            altitude_range = int(input("Введите от какой высоты показывать самолеты: "))
        except ValueError:
            print("Ошибка ввода, только числа")
        else:
            break

    # Получает координаты странны на карте
    get_cords = CoordinateCountry(country)
    # Получает список всех списков в воздушном пространстве полученных координат
    get_plane = Aircraft(*get_cords.get_api())
    # Записывает полученные данный о самолетах в список объектов класса
    recording = recording_plane(get_plane.get_api())
    # Сортирует по высоте полета отсекает самолеты которые ниже указанного порога
    sort_height = PlaneInfo(recording).sorted_by_height(int(altitude_range))
    # Записывает полученные данный о самолетах в json файл (сортирует от большего к меньшему)
    JsonSave().entry_json(sort_height, os.path.join("data", "plane.json"))
    # Получает информацию из json файла
    get_info_of_plane = JsonSave().get_plane_json(
        country, os.path.join("data", "plane.json")
    )[:top_n]
    for x in get_info_of_plane:
        print(
            f"Дата: {x['Дата']}, Позывной: {x['Позывной'].strip()}, Страна регистрации: {x['Страна регистрации']}, "
            f"Скорость: {x['Скорость']}, Высота: {x['Высота']}"
        )
    return "завершено"


if __name__ == "__main__":
    print(user_interface())
