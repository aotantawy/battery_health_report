# Battery health report

## Assumption

- **Voltage imbalance**: if the difference between lowest and highest cell > 0.05V, we flag imbalance.
- **Overheating threshold**: if any cell is > 45C, We flag it as overheated.
- **Voltage type**: Volt
- **Temperature type**: Celsius
- **Configs**: No dynamic runtime configs

## Calculations

- **State of Health (SOH)**: `SOH% = (capacity_full_charge_kwh / capacity_nominal_kwh) * 100`.
- **Cycle count**: Use `charge_cycles` from the log.
- **Voltage imbalance**: 0.05V spread threshold is a conservative line for modern Li-ion cell packs to highlight early imbalance without being too noisy.
- **Temperature thresholds**: Overheating at 45°C is a practical alert level for many packs; temperature imbalance > 10°C flags uneven thermal behavior; undertemp < 5°C highlights cold operation risks.

## Input JSON schema (mock log)

Required fields:

- `vehicle_id` (string)
- `timestamp` (ISO 8601 string)
- `cell_voltages` (array[number], length ≥ 1, units: Volts)
- `cell_temperatures` (array[number], length ≥ 1, same length as `cell_voltages`, units: °C)
- `charge_cycles` (integer ≥ 0)
- `capacity_full_charge_kwh` (number ≥ 0)
- `capacity_nominal_kwh` (number > 0)

Example:

```json
{
  "vehicle_id": "123456789",
  "timestamp": "2025-09-18T10:30:00Z",
  "cell_voltages": [3.71, 3.7, 3.69, 3.55],
  "cell_temperatures": [27, 28, 26, 47],
  "charge_cycles": 322,
  "capacity_full_charge_kwh": 62.5,
  "capacity_nominal_kwh": 70.0
}
```

## Validation & edge cases handled

- Rejects missing required fields
- Ensures `capacity_nominal_kwh` is > 0
- Requires non-empty `cell_voltages` and `cell_temperatures`
- Validates equal lengths for voltage and temperature arrays
- Validates `cycle_history` items are numeric when provided

## Future work

- Add recommendations within the report

## Setup

## Production Setup

### High level flow

![hld](./docs/hld.png)

### APIs

- [[POST]] /api/v1/battery/logs
- [[GET]] /api/v1/battery/reports/{vehicle_id}?start_date={timestamp}&end_date={timestamp}

### Edge cases

- Corrupted signals
- Missing values
