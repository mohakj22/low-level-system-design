from abc import ABC, abstractmethod

from LLD.observer_pattern.observer import Observer


class Observable(ABC):
    def __init__(self, observers: dict[str, Observer]):
        self._observers: dict[str, Observer] = observers

    @abstractmethod
    def add_observer(self, observer_name_key:str, observer: Observer):
        pass

    @abstractmethod
    def remove_observer(self, observer: str):
        pass

    @abstractmethod
    def notify_observers(self):
        pass

    @abstractmethod
    def update_data(self):
        pass

    @abstractmethod
    def get_data(self):
        pass



