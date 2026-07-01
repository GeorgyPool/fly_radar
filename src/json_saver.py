import datetime
import json
import os.path

from src.abc_class import AbcJsonSave


class JsonSave(AbcJsonSave):
    counter_obj = 0

    def __init__(self):
        JsonSave.counter_obj += 1

    @staticmethod
    def entry_json(obj_recording: list, path: str):
        """Записывает в папку data информацию о самолетах в формате Json файла"""
        if not obj_recording:
            return []

        today = datetime.datetime.now()
        today_str = today.strftime("%Y-%m-%d")
        plane_save = [
            {
                "Дата": today_str,
                "Позывной": x.nick_name,
                "Страна регистрации": x.country,
                "Скорость": x.speed,
                "Высота": x.height,
            }
            for x in obj_recording
        ]
        with open(path, "w", encoding="utf-8") as recording:
            json.dump(plane_save, recording, indent=4, ensure_ascii=False)

    @staticmethod
    def get_plane_json(country: str, path: str):
        """Получает информацию из Json файла по указанной стране"""
        if not os.path.exists(path):
            return []

        try:
            with open(path, "r", encoding="utf-8") as read_js:
                load = json.load(read_js)
        except json.JSONDecodeError:
            return []

        country_user = [x for x in load if x["Страна регистрации"] == country]
        if country_user:
            return country_user
        else:
            return []

    @staticmethod
    def delite_json_plane(path, str_del) -> None:
        """Удаляет информацию из json файла по указанному пути"""
        if not os.path.exists(path):
            print("Файл не найден")

        with open(path, "r", encoding="utf-8") as read_file:
            load = json.load(read_file)

        del_info_about = [x for x in load if str(str_del) not in str(x.values())]

        with open(path, "w", encoding="utf-8") as new_recording:
            json.dump(del_info_about, new_recording, indent=4, ensure_ascii=False)


test = JsonSave()
test.delite_json_plane("../data/plane.json", "9144")

with open("../data/plane.json", "r", encoding="utf-8") as r:
    print(r.read())
