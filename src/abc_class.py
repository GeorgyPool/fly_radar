from abc import ABC, abstractmethod


class AbcGetFly(ABC):
    @abstractmethod
    def get_api(self):
        pass


class AbcJsonSave(ABC):
    @staticmethod
    @abstractmethod
    def entry_json(obj_recording: list | dict, path: str):
        pass

    @staticmethod
    @abstractmethod
    def get_plane_json(country: str, path: str):
        pass

    @staticmethod
    @abstractmethod
    def delite_json_plane(path, str_del):
        pass
