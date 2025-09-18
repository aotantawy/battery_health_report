"""
Data models for battery health reporting.

This module contains the data classes used throughout the battery health system.
"""

from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass
class BatteryData:
    """Data class for battery diagnostic information."""
    vehicle_id: str
    timestamp: str
    cell_voltages: List[float]
    cell_temperatures: List[float]
    charge_cycles: int
    capacity_full_charge_kwh: float
    capacity_nominal_kwh: float


@dataclass
class BatteryHealthReport:
    """Data class for battery health report results."""
    vehicle_id: str
    timestamp: str
    state_of_health_percent: float
    charge_cycles: int
    anomalies: List[str]
    cell_analysis: Dict[str, Any]


