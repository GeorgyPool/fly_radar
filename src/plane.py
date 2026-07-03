class Plane:
    __slots__ = ("nick_name", "country", "speed", "height")
    counter_plane = 0

    def __init__(
        self, nick_name: str, country: str, speed: int | float, height: int | float
    ):
        self.nick_name = nick_name
        self.country = country
        self.speed = speed
        self.height = height
        Plane.counter_plane += 1

    def __str__(self) -> str:
        return (
            f"Позывной: {self.nick_name}, Страна регистрации: {self.country}, "
            f"Скорость: {self.speed}, Высота: {self.height}"
        )


class PlaneInfo:
    __slots__ = ("__aero_list",)

    def __init__(self, aero_list: list):
        self.__aero_list = aero_list

    def __repr__(self) -> str:
        return f"{type(self.__aero_list)}"

    def get_info(self) -> str:
        """Возвращает информацию о самолетах"""
        if self.__aero_list:
            str_plane = ""
            for plane in self.__aero_list:
                str_plane += f"{str(plane)}\n"
            return str_plane
        else:
            return ""

    def sort_by_speed(self, speed_limit: int | float = None) -> list:
        """Сортировка по скорости от большего к меньшему"""
        if not self.__aero_list:
            return []

        clear_list = [x for x in self.__aero_list if x.speed is not None]
        if speed_limit is None:
            set_speed = sorted(clear_list, key=lambda x: x.speed, reverse=True)
            return set_speed

        else:
            minimum = [x for x in clear_list if float(x.speed) > float(speed_limit)]
            set_speed = sorted(minimum, key=lambda x: x.speed, reverse=True)
            return set_speed

    def sorted_by_height(self, limit_height: int | float = None) -> list:
        """Сортирует по высоте от большего к меньшему"""
        if not self.__aero_list:
            return []

        clear_list = [x for x in self.__aero_list if x.height is not None]
        if limit_height is None:
            set_height = sorted(clear_list, key=lambda x: x.height, reverse=True)
            return set_height

        else:
            minimum = [x for x in clear_list if float(x.height) > float(limit_height)]
            set_height = sorted(minimum, key=lambda x: x.height, reverse=True)
            return set_height
