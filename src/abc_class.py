from abc import ABC, abstractmethod


class AbcGetFly(ABC):
    @abstractmethod
    def get_api(self):
        pass
