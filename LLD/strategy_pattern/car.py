from abc import ABC
from decimal import Decimal
from typing import TypeAlias
from .driving_strategy import *

DrivingStrategyTypeInput : TypeAlias = DrivingStrategyType | str | None

class Car(ABC):
    def __init__(self, name: str, color: str, driving_strategy: DrivingStrategy):
        self.name = name
        self.color = color
        self._driving_strategy = driving_strategy

    def drive(self):
        self._driving_strategy.drive()


class SuzukiCar(Car):
    def __init__(
        self,
        name: str,
        color: str,
        driving_strategy_type: DrivingStrategyTypeInput,
        driving_speed: Decimal,
        engine: str
    ):
        driving_strategy : DrivingStrategy = get_driving_strategy(driving_strategy_type)
        super().__init__(name, color, driving_strategy)
        self.driving_speed = driving_speed
        self.engine = engine

swift: SuzukiCar = SuzukiCar("SuzukiCar", "blue", "high-fi" , Decimal(100), "1200cc")
swift.drive()