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
        
        return BatteryData(**data)
    
    def calculate_state_of_health(self, data: BatteryData) -> float:
        soh = (data.capacity_full_charge_kwh / data.capacity_nominal_kwh) * 100
        return round(soh, 2)
    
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
            charge_cycles=data.charge_cycles,
            anomalies=anomalies if anomalies else ["No anomalies detected"],
            cell_analysis=cell_analysis
        )
