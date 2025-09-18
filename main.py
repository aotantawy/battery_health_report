#!/usr/bin/env python3
"""
Main entry point for the battery health report system.

This module analyzes battery health from the sample.json file.
"""

import sys
from pathlib import Path

from analyzer import BatteryHealthAnalyzer
from report_formatter import ReportFormatter


def main():
    sample_path = 'sample.json'
    
    try:
        if not Path(sample_path).exists():
            print(f"Error: Sample file '{sample_path}' not found.")
            sys.exit(1)
        
        analyzer = BatteryHealthAnalyzer()
        formatter = ReportFormatter()
        
        battery_data = analyzer.load_data_from_json(sample_path)
        
        report = analyzer.analyze_battery_health(battery_data)
        
        print("\n" + formatter.format_report(report))
            
    except Exception as e:
        print(f"Error analyzing battery health: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
