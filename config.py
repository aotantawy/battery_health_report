"""
Configuration constants for battery health analysis.

This module contains all the configurable thresholds and constants used
throughout the battery health analysis system.
"""


class BatteryThresholds:    
    # Voltage thresholds (in Volts)
    VOLTAGE_IMBALANCE_THRESHOLD = 0.05
    LOW_VOLTAGE_THRESHOLD = 3.0
    NORMAL_VOLTAGE_RANGE = (3.6, 4.2)  # Normal operating voltage range (min, max)
    
    # Temperature thresholds (in Celsius)
    OVERHEATING_THRESHOLD = 45.0
    TEMPERATURE_IMBALANCE_THRESHOLD = 10.0
    UNDERTEMP_THRESHOLD = 5.0