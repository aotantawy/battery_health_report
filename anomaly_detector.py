"""
Anomaly detection module for battery health analysis.

This module contains all the logic for detecting basic battery anomalies
including voltage imbalances and temperature issues.
"""

from typing import List
from models import BatteryData
from config import BatteryThresholds


class AnomalyDetector:    
    def __init__(self, thresholds: BatteryThresholds = None):
        self.thresholds = thresholds or BatteryThresholds()
    
    def detect_voltage_anomalies(self, voltages: List[float]) -> List[str]:
        anomalies = []
        
        if not voltages:
            return ["No voltage data available"]
        
        min_voltage = min(voltages)
        max_voltage = max(voltages)
        voltage_spread = max_voltage - min_voltage
        
        # Check voltage imbalance
        if voltage_spread > self.thresholds.VOLTAGE_IMBALANCE_THRESHOLD:
            anomalies.append(
                f"Voltage imbalance detected: {voltage_spread:.3f}V spread "
                f"(threshold: {self.thresholds.VOLTAGE_IMBALANCE_THRESHOLD}V)"
            )
        
        # Check for critically low voltages
        low_voltage_cells = [i for i, v in enumerate(voltages) if v < self.thresholds.LOW_VOLTAGE_THRESHOLD]
        if low_voltage_cells:
            anomalies.append(
                f"Critically low voltage in cells: {[i+1 for i in low_voltage_cells]} "
                f"(below {self.thresholds.LOW_VOLTAGE_THRESHOLD}V)"
            )
        
        # Check for cells outside normal operating range
        out_of_range_cells = [
            i for i, v in enumerate(voltages) 
            if not (self.thresholds.NORMAL_VOLTAGE_RANGE[0] <= v <= self.thresholds.NORMAL_VOLTAGE_RANGE[1])
        ]
        if out_of_range_cells:
            anomalies.append(
                f"Cells outside normal voltage range ({self.thresholds.NORMAL_VOLTAGE_RANGE[0]}-{self.thresholds.NORMAL_VOLTAGE_RANGE[1]}V): "
                f"cells {[i+1 for i in out_of_range_cells]}"
            )
        
        return anomalies
    
    def detect_temperature_anomalies(self, temperatures: List[float]) -> List[str]:
        anomalies = []
        
        if not temperatures:
            return ["No temperature data available"]
        
        min_temp = min(temperatures)
        max_temp = max(temperatures)
        temp_spread = max_temp - min_temp
        
        # Check for overheating
        overheated_cells = [i for i, t in enumerate(temperatures) if t > self.thresholds.OVERHEATING_THRESHOLD]
        if overheated_cells:
            anomalies.append(
                f"Overheating detected in cells: {[i+1 for i in overheated_cells]} "
                f"(above {self.thresholds.OVERHEATING_THRESHOLD}°C)"
            )
        
        # Check for temperature imbalance
        if temp_spread > self.thresholds.TEMPERATURE_IMBALANCE_THRESHOLD:
            anomalies.append(
                f"Temperature imbalance detected: {temp_spread:.1f}°C spread "
                f"(threshold: {self.thresholds.TEMPERATURE_IMBALANCE_THRESHOLD}°C)"
            )
        
        # Check for undertemperature
        cold_cells = [i for i, t in enumerate(temperatures) if t < self.thresholds.UNDERTEMP_THRESHOLD]
        if cold_cells:
            anomalies.append(
                f"Undertemperature in cells: {[i+1 for i in cold_cells]} "
                f"(below {self.thresholds.UNDERTEMP_THRESHOLD}°C)"
            )
        
        return anomalies
    
    
    def detect_all_anomalies(self, data: BatteryData) -> List[str]:
        anomalies = []
        anomalies.extend(self.detect_voltage_anomalies(data.cell_voltages))
        anomalies.extend(self.detect_temperature_anomalies(data.cell_temperatures))
        
        return anomalies
