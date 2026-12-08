# BPD Dataset Audit

## calls_for_service.csv
- Rows: 362,868
- Columns: 12
- Duplicate full rows: 0

### Columns and missingness

- `Incident_Number`: str, 0.0% missing
- `CreateDatetime`: str, 0.0% missing
- `Call_Type`: str, 0.0% missing
- `Source`: str, 0.0% missing
- `Progress`: str, 0.0% missing
- `Priority`: str, 0.0% missing
- `Dispositions`: str, 0.1% missing
- `Block_Address`: str, 0.0% missing
- `City`: str, 0.0% missing
- `ZIP_Code`: float64, 0.3% missing
- `NonBerkeley_Address`: str, 99.4% missing
- `ObjectId`: int64, 0.0% missing

### Possible date columns

**CreateDatetime**
- Sample values: ['2026/12/05 13:31:03+00', '2026/12/05 10:23:37+00', '2026/12/05 10:16:20+00']
- Parseable range: 2021-01-01 08:03:50+00:00 to 2026-12-05 13:31:03+00:00

## collision_data.csv
- Rows: 16,639
- Columns: 19
- Duplicate full rows: 0

### Columns and missingness

- `DateTime`: str, 0.6% missing
- `Date`: str, 0.6% missing
- `Time`: str, 0.6% missing
- `Month`: float64, 0.6% missing
- `Year`: float64, 0.6% missing
- `Day of Week`: float64, 0.6% missing
- `Hour`: float64, 0.6% missing
- `Accident Location`: str, 0.0% missing
- `PCF Description`: str, 0.0% missing
- `PCF Category`: str, 0.0% missing
- `Involved Objects`: str, 0.0% missing
- `Party at Fault`: str, 0.0% missing
- `Suspected Serious Injury`: int64, 0.0% missing
- `Suspected Minor Injury`: int64, 0.0% missing
- `Suspected Possible Injury`: int64, 0.0% missing
- `Injury Severity`: str, 0.0% missing
- `ObjectId`: int64, 0.0% missing
- `x`: float64, 0.0% missing
- `y`: float64, 0.0% missing

### Possible date columns

**DateTime**
- Sample values: ['2022/01/02 03:38:00+00', '2022/06/10 18:19:00+00', '2022/09/18 01:38:00+00']
- Parseable range: 2007-12-04 00:30:00+00:00 to 2026-11-02 03:15:00+00:00
**Date**
- Sample values: ['2022-01-01', '2022-06-10', '2022-09-17']
- Parseable range: 2007-12-03 00:00:00+00:00 to 2026-11-01 00:00:00+00:00
**Time**
- Sample values: ['19:38:00', '11:19:00', '18:38:00']
- Parseable range: 2026-12-08 01:00:00+00:00 to 2026-12-08 23:59:00+00:00
