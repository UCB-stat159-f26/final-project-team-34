
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

calls = pd.read_csv(
    ROOT / "data/raw/calls_for_service.csv",
    low_memory=False
)

print("\n=== DATASET DIMENSIONS ===")
print(f"Rows: {len(calls):,}")
print(f"Columns: {len(calls.columns)}")

print("\n=== COLUMN NAMES ===")
print(calls.columns.tolist())

print("\n=== DATA TYPES ===")
print(calls.dtypes)

print("\n=== FIRST FIVE ROWS ===")
print(calls.head().to_string(index=False))

print("\n=== MISSING VALUES ===")
missing = pd.DataFrame({
    "count": calls.isna().sum(),
    "percent": calls.isna().mean() * 100
})
print(missing.round(3))

print("\n=== UNIQUE VALUES PER COLUMN ===")
print(calls.nunique())

print("\n=== DUPLICATE ROWS ===")
print(calls.duplicated().sum())

print("\n=== DUPLICATE INCIDENT NUMBERS ===")
print(calls["Incident_Number"].duplicated().sum())

# Examine date coverage using Berkeley local time.
timestamps = pd.to_datetime(
    calls["CreateDatetime"],
    errors="coerce",
    utc=True
).dt.tz_convert("America/Los_Angeles")

print("\n=== DATE RANGE (LOCAL TIME) ===")
print("Earliest:", timestamps.min())
print("Latest:", timestamps.max())
print("Invalid or missing timestamps:", timestamps.isna().sum())

print("\n=== CALLS PER YEAR ===")
print(timestamps.dt.year.value_counts().sort_index())

print("\n=== ALL CALL TYPES ===")
print(calls["Call_Type"].value_counts(dropna=False).to_string())

print("\n=== CALL PRIORITIES ===")
print(calls["Priority"].value_counts(dropna=False))

print("\n=== CALL SOURCES ===")
print(calls["Source"].value_counts(dropna=False))

print("\n=== CALL PROGRESS ===")
print(calls["Progress"].value_counts(dropna=False))

print("\n=== CALL DISPOSITIONS ===")
print(calls["Dispositions"].value_counts(dropna=False).to_string())

print("\n=== CITY ===")
print(calls["City"].value_counts(dropna=False).head(30))
