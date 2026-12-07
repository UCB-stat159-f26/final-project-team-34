
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

collisions = pd.read_csv(
    ROOT / "data/raw/collision_data.csv",
    low_memory=False
)

print("\n=== DATASET DIMENSIONS ===")
print(f"Rows: {len(collisions):,}")
print(f"Columns: {len(collisions.columns)}")

print("\n=== COLUMN NAMES ===")
print(collisions.columns.tolist())

print("\n=== DATA TYPES ===")
print(collisions.dtypes)

print("\n=== FIRST FIVE ROWS ===")
print(collisions.head().to_string(index=False))

print("\n=== MISSING VALUES ===")
missing = pd.DataFrame({
    "count": collisions.isna().sum(),
    "percent": collisions.isna().mean() * 100
})
print(missing.round(3))

print("\n=== UNIQUE VALUES PER COLUMN ===")
print(collisions.nunique())

print("\n=== DUPLICATE ROWS ===")
print(collisions.duplicated().sum())

print("\n=== DUPLICATE OBJECT IDS ===")
print(collisions["ObjectId"].duplicated().sum())

dates = pd.to_datetime(collisions["Date"], errors="coerce")

print("\n=== DATE RANGE ===")
print("Earliest:", dates.min())
print("Latest:", dates.max())
print("Invalid or missing dates:", dates.isna().sum())

print("\n=== COLLISIONS PER YEAR ===")
print(collisions["Year"].value_counts().sort_index())

print("\n=== INJURY SEVERITY ===")
print(collisions["Injury Severity"].value_counts(dropna=False))

print("\n=== INJURY COUNTS ===")
injury_columns = [
    "Suspected Serious Injury",
    "Suspected Minor Injury",
    "Suspected Possible Injury"
]
print(collisions[injury_columns].describe())

print("\n=== COLLISIONS BY HOUR ===")
print(collisions["Hour"].value_counts(dropna=False).sort_index())

print("\n=== DAY OF WEEK ===")
print(
    collisions["Day of Week"]
    .value_counts(dropna=False)
    .sort_index()
)

print("\n=== PRIMARY COLLISION FACTOR CATEGORY ===")
print(collisions["PCF Category"].value_counts(dropna=False))

print("\n=== PARTY AT FAULT ===")
print(collisions["Party at Fault"].value_counts(dropna=False))

print("\n=== TIME ZONE CONSISTENCY CHECK ===")

# Test the hypothesis that DateTime is stored in UTC.
utc_datetime = pd.to_datetime(
    collisions["DateTime"],
    errors="coerce",
    utc=True
)

local_datetime = utc_datetime.dt.tz_convert(
    "America/Los_Angeles"
)

recorded_datetime = pd.to_datetime(
    collisions["Date"].astype(str)
    + " "
    + collisions["Time"].astype(str),
    errors="coerce"
)

converted_datetime = local_datetime.dt.tz_localize(None)

valid = converted_datetime.notna() & recorded_datetime.notna()

matches = (
    converted_datetime[valid] == recorded_datetime[valid]
)

print("Comparable timestamps:", valid.sum())
print("Matching timestamps:", matches.sum())
print("Nonmatching timestamps:", (~matches).sum())

if valid.any():
    print(f"Percent matching: {matches.mean() * 100:.2f}%")

print("\n=== DAY OF WEEK CONSISTENCY CHECK ===")

weekday_check = pd.crosstab(
    dates.dt.day_name(),
    collisions["Day of Week"]
)

print(weekday_check)
