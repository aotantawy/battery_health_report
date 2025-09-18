import json
from pathlib import Path
from typing import Dict, Any
from models import BatteryData


class BatteryDataLoader:
    
    def load_from_json(self, file_path: str) -> BatteryData:
        if not Path(file_path).exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        with open(file_path, 'r') as f:
            data = json.load(f)
        
        self._validate_required_fields(data)
        return BatteryData(**data)
    
    def _validate_required_fields(self, data: Dict[str, Any]) -> None:
        required_fields = [
            'vehicle_id', 'timestamp', 'cell_voltages', 'cell_temperatures',
            'charge_cycles', 'capacity_full_charge_kwh', 'capacity_nominal_kwh'
        ]
        
        missing_fields = [field for field in required_fields if field not in data]
        if missing_fields:
            raise ValueError(f"Missing required fields: {missing_fields}")
