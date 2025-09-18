from dataclasses import dataclass
from typing import List


@dataclass
class VoltageStats:
    min: float
    max: float
    mean: float
    spread: float


@dataclass
class TemperatureStats:
    min: float
    max: float
    mean: float
    spread: float


@dataclass
class CellAnalysis:
    cell_count: int
    voltage_stats: VoltageStats
    temperature_stats: TemperatureStats


@dataclass
class BatteryData:
    vehicle_id: str
    timestamp: str
    cell_voltages: List[float]
    cell_temperatures: List[float]
    charge_cycles: int
    capacity_full_charge_kwh: float
    capacity_nominal_kwh: float

    def __post_init__(self):
        self._validate()

    def _validate(self) -> None:
        if self.capacity_nominal_kwh is None or self.capacity_nominal_kwh <= 0:
            raise ValueError("capacity_nominal_kwh must be a positive number")

        if not self.cell_voltages or not isinstance(self.cell_voltages, list):
            raise ValueError("cell_voltages must be a non-empty list")
        if not self.cell_temperatures or not isinstance(self.cell_temperatures, list):
            raise ValueError("cell_temperatures must be a non-empty list")

        if len(self.cell_voltages) != len(self.cell_temperatures):
            raise ValueError(
                "cell_voltages and cell_temperatures must have the same length"
            )



@dataclass
class BatteryHealthReport:
    vehicle_id: str
    timestamp: str
    state_of_health_percent: float
    charge_cycles: int
    anomalies: List[str]
    cell_analysis: CellAnalysis


