import json

import requests

from src.abc_class import AbcGetFly


class CoordinateCountry(AbcGetFly):
    """Класс для получения координат странны на карте"""

    __slots__ = ("__url", "__headers", "__params", "country")

    def __init__(self, country):
        self.__url = "https://nominatim.openstreetmap.org/search"
        self.__headers = {"User-Agent": "test-app/1.0"}
        self.__params = {"country": country, "format": "json", "limit": 1}

    def __repr__(self):
        return f"CoordinateCountry (url={self.__url} headers={self.__headers} params={self.__params})"

    def get_api(self):
        """Метод для получения координат странны по API
        возвращает список координат странны"""
        try:
            response = requests.get(
                url=self.__url, headers=self.__headers, params=self.__params, timeout=15
            )
            if response.status_code == 200:
                try:
                    data = response.json()[0].get("boundingbox", [])
                    return data
                except IndexError as e:
                    print(e, f"{CoordinateCountry.__name__}")
                    return []
            else:
                return []
        except requests.RequestException:
            return []
        except json.JSONDecodeError:
            return []


class Aircraft(AbcGetFly):
    """Метод для получения самолетов в воздушном пространстве странны
    по указанным координатам"""

    __slots__ = ("__url", "lamin", "lamax", "lomin", "lomax")

    def __init__(self, lamin=None, lamax=None, lomin=None, lomax=None):
        self.__url = "https://opensky-network.org/api/states/all?"
        self.lamin = lamin
        self.lamax = lamax
        self.lomin = lomin
        self.lomax = lomax

    def __repr__(self):
        return (
            f"Aircraft (url={self.__url}, координаты {self.lamin} {self.lamax}"
            f" {self.lomin} {self.lomax})"
        )

    def get_api(self):
        """Метод для получения информации о самолетах в воздушном пространстве
        по указанным координатам"""
        if any(val is None for val in (self.lamin, self.lamax, self.lomin, self.lomax)):
            return []

        params = {
            "lamin": self.lamin,
            "lamax": self.lamax,
            "lomin": self.lomin,
            "lomax": self.lomax,
        }

        try:
            response = requests.get(url=self.__url, params=params, timeout=15)
            if response.status_code == 200:
                return response.json().get("states", [])
            else:
                return []
        except requests.RequestException:
            return []
        except json.JSONDecodeError:
            return []
