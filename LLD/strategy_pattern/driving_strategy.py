from abc import ABC
from enum import Enum

__all__ = ["get_driving_strategy", "DrivingStrategyType", "DrivingStrategy"]

class DrivingStrategy(ABC):
    def drive(self):
        pass

class DrivingStrategyType(Enum):
    NORMAL = "NORMAL",
    SPORTS_VEHICLE = "SPORTS_VEHICLE"
    HEAVY_VEHICLE = "HEAVY_VEHICLE"

def get_driving_strategy(strategy_type: DrivingStrategyType | str | None) -> DrivingStrategy:
    match strategy_type:
        case DrivingStrategyType.HEAVY_VEHICLE:
            return _HeavyVehicleDrivingStrategy()
        case DrivingStrategyType.SPORTS_VEHICLE:
            return _SportsVehicleDrivingStrategy()
        case _:
            return _NormalVehicleDrivingStrategy()

class _NormalVehicleDrivingStrategy(DrivingStrategy):
    def drive(self):
        print("This is a normal driving strategy")

class _SportsVehicleDrivingStrategy(DrivingStrategy):
    def drive(self):
        print("This is a sport driving strategy")

class _HeavyVehicleDrivingStrategy(DrivingStrategy):
    def drive(self):
        print("This is a heavy driving strategy")
