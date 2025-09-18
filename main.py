#!/usr/bin/env python3
import sys
from pathlib import Path
from analyzer import BatteryHealthAnalyzer
from anomaly_detector import AnomalyDetector
from config import BatteryThresholds
from data_loader import BatteryDataLoader
from report_formatter import ReportFormatter


def main():
    sample_path = 'sample.json'
    
    try:
        if not Path(sample_path).exists():
            print(f"Error: Sample file '{sample_path}' not found.")
            sys.exit(1)
        
        data_loader = BatteryDataLoader()
        thresholds = BatteryThresholds()
        anomaly_detector = AnomalyDetector(thresholds)
        analyzer = BatteryHealthAnalyzer(anomaly_detector)
        formatter = ReportFormatter()
        
        battery_data = data_loader.load_from_json(sample_path)
        report = analyzer.analyze_battery_health(battery_data)
        print("\n" + formatter.format_report(report))
            
    except Exception as e:
        print(f"Error analyzing battery health: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
