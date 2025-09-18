"""
Report formatting module for battery health analysis.

This module handles the formatting and presentation of battery health reports.
"""

from models import BatteryHealthReport


class ReportFormatter:    
    def format_report(self, report: BatteryHealthReport) -> str:
        output = []
        output.append("="*60)
        output.append("BATTERY HEALTH REPORT")
        output.append("="*60)
        output.append(f"Vehicle ID: {report.vehicle_id}")
        output.append(f"Report Timestamp: {report.timestamp}")
        output.append("")
        
        output.append("BATTERY STATUS:")
        output.append(f"  State of Health (SOH): {report.state_of_health_percent}%")
        output.append(f"  Charge Cycles: {report.charge_cycles}")
        output.append("")
        
        output.append("CELL ANALYSIS:")
        output.append(f"  Number of cells monitored: {report.cell_analysis['cell_count']}")
        output.append(f"  Voltage range: {report.cell_analysis['voltage_stats']['min']:.2f}V - {report.cell_analysis['voltage_stats']['max']:.2f}V")
        output.append(f"  Temperature range: {report.cell_analysis['temperature_stats']['min']:.1f}°C - {report.cell_analysis['temperature_stats']['max']:.1f}°C")
        output.append("")
        
        output.append("ANOMALIES DETECTED:")
        for i, anomaly in enumerate(report.anomalies, 1):
            output.append(f"  {i}. {anomaly}")
        output.append("")
        
        output.append("="*60)
        
        return "\n".join(output)
    
    
