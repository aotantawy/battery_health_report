from dataclasses import dataclass
from typing import Tuple


@dataclass
class BatteryThresholds:
    voltage_imbalance_threshold: float = 0.05
    low_voltage_threshold: float = 3.0
    normal_voltage_range: Tuple[float, float] = (3.6, 4.2)
    overheating_threshold: float = 45.0
    temperature_imbalance_threshold: float = 10.0
    undertemp_threshold: float = 5.0