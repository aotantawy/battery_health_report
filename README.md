# Battery health report

## Assumption

- **Voltage imbalance**: if the difference between lowest and highest cell > 0.05V, we flag imbalance.
- **Overheating threshold**: if any cell is > 45C, We flag it as overheated.

## Future work

- Add recommendations within the report

## Setup

## Production Setup

### High level flow

### APIs

- [[POST]] /api/v1/battery/logs
- [[GET]] /api/v1/battery/reports/{vehicle_id}?start_date={timestamp}&end_date={timestamp}

### Edge cases

- Corrupted signals
- Missing values