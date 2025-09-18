"""
Core battery health analysis module.

This module contains the main BatteryHealthAnalyzer class responsible for
coordinating battery health analysis, including SOH calculation and
overall health assessment.
"""

import json
import statistics
from typing import Dict

from models import BatteryData, BatteryHealthReport
from config import BatteryThresholds
from anomaly_detector import AnomalyDetector


class BatteryHealthAnalyzer:
    def __init__(self, thresholds: BatteryThresholds = None):
        self.thresholds = thresholds or BatteryThresholds()
        self.anomaly_detector = AnomalyDetector(self.thresholds)
    
    def load_data_from_json(self, json_file_path: str) -> BatteryData:
        with open(json_file_path, 'r') as f:
            data = json.load(f)
        
        # Validate required fields
        required_fields = [
            'vehicle_id', 'timestamp', 'cell_voltages', 'cell_temperatures',
            'charge_cycles', 'capacity_full_charge_kwh', 'capacity_nominal_kwh'
        ]
        
        missing_fields = [field for field in required_fields if field not in data]
        if missing_fields:
            raise ValueError(f"Missing required fields: {missing_fields}")
        
        battery_data = BatteryData(**data)
        self._validate_battery_data(battery_data)
        return battery_data

    def _validate_battery_data(self, data: BatteryData) -> None:
        # Ensure nominal capacity is positive and non-zero
        if data.capacity_nominal_kwh is None or data.capacity_nominal_kwh <= 0:
            raise ValueError("capacity_nominal_kwh must be a positive number")

        # Ensure lists are present and non-empty
        if not data.cell_voltages or not isinstance(data.cell_voltages, list):
            raise ValueError("cell_voltages must be a non-empty list")
        if not data.cell_temperatures or not isinstance(data.cell_temperatures, list):
            raise ValueError("cell_temperatures must be a non-empty list")

        # Ensure lengths match (voltages and temperatures correspond to same cells)
        if len(data.cell_voltages) != len(data.cell_temperatures):
            raise ValueError(
                "cell_voltages and cell_temperatures must have the same length"
            )
    
    def calculate_state_of_health(self, data: BatteryData) -> float:
        if data.capacity_nominal_kwh == 0:
            raise ValueError("capacity_nominal_kwh cannot be zero")
        soh = (data.capacity_full_charge_kwh / data.capacity_nominal_kwh) * 100
        return round(soh, 2)
    
    def compute_charge_cycles(self, data: BatteryData) -> int:
        """Return reported charge cycle count."""
        return int(data.charge_cycles)

    def generate_cell_analysis(self, data: BatteryData) -> Dict[str, any]:
        cell_analysis = {
            "voltage_stats": {
                "min": min(data.cell_voltages),
                "max": max(data.cell_voltages),
                "mean": statistics.mean(data.cell_voltages),
                "spread": max(data.cell_voltages) - min(data.cell_voltages)
            },
            "temperature_stats": {
                "min": min(data.cell_temperatures),
                "max": max(data.cell_temperatures),
                "mean": statistics.mean(data.cell_temperatures),
                "spread": max(data.cell_temperatures) - min(data.cell_temperatures)
            },
            "cell_count": len(data.cell_voltages)
        }
        
        return cell_analysis
    
    def analyze_battery_health(self, data: BatteryData) -> BatteryHealthReport:
        # Validate data before analysis (in case data is constructed from other sources)
        self._validate_battery_data(data)
        # Calculate State of Health
        soh = self.calculate_state_of_health(data)
        
        # Detect all types of anomalies
        anomalies = self.anomaly_detector.detect_all_anomalies(data)
        
        # Generate cell-level analysis
        cell_analysis = self.generate_cell_analysis(data)
        
        return BatteryHealthReport(
            vehicle_id=data.vehicle_id,
            timestamp=data.timestamp,
            state_of_health_percent=soh,
            charge_cycles=self.compute_charge_cycles(data),
            anomalies=anomalies if anomalies else ["No anomalies detected"],
            cell_analysis=cell_analysis
        )
