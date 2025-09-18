import statistics
from models import BatteryData, BatteryHealthReport, VoltageStats, TemperatureStats, CellAnalysis
from anomaly_detector import AnomalyDetector


class BatteryHealthAnalyzer:
    def __init__(self, anomaly_detector: AnomalyDetector):
        self.anomaly_detector = anomaly_detector
    
    
    def calculate_state_of_health(self, data: BatteryData) -> float:
        if data.capacity_nominal_kwh == 0:
            raise ValueError("capacity_nominal_kwh cannot be zero")
        soh = (data.capacity_full_charge_kwh / data.capacity_nominal_kwh) * 100
        return round(soh, 2)
    
    def compute_charge_cycles(self, data: BatteryData) -> int:
        return int(data.charge_cycles)

    def generate_cell_analysis(self, data: BatteryData) -> CellAnalysis:
        voltage_stats = VoltageStats(
            min=min(data.cell_voltages),
            max=max(data.cell_voltages),
            mean=statistics.mean(data.cell_voltages),
            spread=max(data.cell_voltages) - min(data.cell_voltages)
        )
        
        temperature_stats = TemperatureStats(
            min=min(data.cell_temperatures),
            max=max(data.cell_temperatures),
            mean=statistics.mean(data.cell_temperatures),
            spread=max(data.cell_temperatures) - min(data.cell_temperatures)
        )
        
        return CellAnalysis(
            cell_count=len(data.cell_voltages),
            voltage_stats=voltage_stats,
            temperature_stats=temperature_stats
        )
    
    def analyze_battery_health(self, data: BatteryData) -> BatteryHealthReport:
        soh = self.calculate_state_of_health(data)
        anomalies = self.anomaly_detector.detect_all_anomalies(data)
        cell_analysis = self.generate_cell_analysis(data)
        
        return BatteryHealthReport(
            vehicle_id=data.vehicle_id,
            timestamp=data.timestamp,
            state_of_health_percent=soh,
            charge_cycles=self.compute_charge_cycles(data),
            anomalies=anomalies if anomalies else ["No anomalies detected"],
            cell_analysis=cell_analysis
        )
