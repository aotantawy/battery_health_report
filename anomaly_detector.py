from typing import List
from models import BatteryData
from config import BatteryThresholds


class AnomalyDetector:    
    def __init__(self, thresholds: BatteryThresholds):
        self.thresholds = thresholds
    
    def detect_voltage_anomalies(self, data: BatteryData) -> List[str]:
        anomalies = []
        voltages = data.cell_voltages
        
        if not voltages:
            return ["No voltage data available"]
        
        min_voltage = min(voltages)
        max_voltage = max(voltages)
        voltage_spread = max_voltage - min_voltage
        
        if voltage_spread > self.thresholds.voltage_imbalance_threshold:
            anomalies.append(
                f"Voltage imbalance detected: {voltage_spread:.3f}V spread "
                f"(threshold: {self.thresholds.voltage_imbalance_threshold}V)"
            )
        
        low_voltage_cells = [i for i, v in enumerate(voltages) if v < self.thresholds.low_voltage_threshold]
        if low_voltage_cells:
            anomalies.append(
                f"Critically low voltage in cells: {[i+1 for i in low_voltage_cells]} "
                f"(below {self.thresholds.low_voltage_threshold}V)"
            )
        
        out_of_range_cells = [
            i for i, v in enumerate(voltages) 
            if not (self.thresholds.normal_voltage_range[0] <= v <= self.thresholds.normal_voltage_range[1])
        ]
        if out_of_range_cells:
            anomalies.append(
                f"Cells outside normal voltage range ({self.thresholds.normal_voltage_range[0]}-{self.thresholds.normal_voltage_range[1]}V): "
                f"cells {[i+1 for i in out_of_range_cells]}"
            )
        
        return anomalies
    
    def detect_temperature_anomalies(self, data: BatteryData) -> List[str]:
        anomalies = []
        temperatures = data.cell_temperatures
        
        if not temperatures:
            return ["No temperature data available"]
        
        min_temp = min(temperatures)
        max_temp = max(temperatures)
        temp_spread = max_temp - min_temp
        
        overheated_cells = [i for i, t in enumerate(temperatures) if t > self.thresholds.overheating_threshold]
        if overheated_cells:
            anomalies.append(
                f"Overheating detected in cells: {[i+1 for i in overheated_cells]} "
                f"(above {self.thresholds.overheating_threshold}°C)"
            )
        
        if temp_spread > self.thresholds.temperature_imbalance_threshold:
            anomalies.append(
                f"Temperature imbalance detected: {temp_spread:.1f}°C spread "
                f"(threshold: {self.thresholds.temperature_imbalance_threshold}°C)"
            )
        
        cold_cells = [i for i, t in enumerate(temperatures) if t < self.thresholds.undertemp_threshold]
        if cold_cells:
            anomalies.append(
                f"Undertemperature in cells: {[i+1 for i in cold_cells]} "
                f"(below {self.thresholds.undertemp_threshold}°C)"
            )
        
        return anomalies
    
    
    def detect_all_anomalies(self, data: BatteryData) -> List[str]:
        anomalies = []
        anomalies.extend(self.detect_voltage_anomalies(data))
        anomalies.extend(self.detect_temperature_anomalies(data))
        return anomalies
