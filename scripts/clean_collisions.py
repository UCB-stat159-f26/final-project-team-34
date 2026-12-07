
"""Clean Berkeley collision data for temporal analysis."""

from pathlib import Path

import pandas as pd

from scripts.data_utils import (
    extract_time_variables,
    classify_injury_status
)


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/raw/collision_data.csv"
OUTPUT = ROOT / "data/processed/collisions_clean.csv"


def main():
    collisions = pd.read_csv(INPUT, low_memory=False)

    print(f"Original records: {len(collisions):,}")

    # Use the verified local date and time fields.
    collisions["local_datetime"] = pd.to_datetime(
        collisions["Date"] + " " + collisions["Time"],
        errors="coerce"
    )

    missing = collisions["local_datetime"].isna().sum()
    print(f"Invalid or missing timestamps: {missing:,}")

    collisions = collisions.dropna(
        subset=["local_datetime"]
    ).copy()

    collisions = extract_time_variables(
        collisions, "local_datetime"
    )

    # Preserve the original severity classification.
    collisions["severity"] = collisions["Injury Severity"]

    collisions["injury_status"] = collisions[
        "severity"
    ].map(classify_injury_status)

    # Number of recorded nonfatal injuries.
    collisions["recorded_nonfatal_injuries"] = (
        collisions["Suspected Serious Injury"]
        + collisions["Suspected Minor Injury"]
        + collisions["Suspected Possible Injury"]
    )

    columns = [
        "ObjectId",
        "datetime",
        "date",
        "year",
        "month",
        "hour",
        "weekday",
        "weekend",
        "severity",
        "injury_status",
        "recorded_nonfatal_injuries",
        "Suspected Serious Injury",
        "Suspected Minor Injury",
        "Suspected Possible Injury",
        "Accident Location",
        "PCF Category",
        "PCF Description",
        "Involved Objects",
        "Party at Fault"
    ]

    collisions = collisions[columns]

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    collisions.to_csv(OUTPUT, index=False)

    print(f"\nCleaned records: {len(collisions):,}")

    print("\n=== COLLISIONS BY YEAR ===")
    print(collisions.groupby("year").size())

    print("\n=== SEVERITY COUNTS ===")
    print(collisions["severity"].value_counts())

    print("\n=== INJURY STATUS COUNTS ===")
    print(collisions["injury_status"].value_counts())

    print("\n=== SEVERITY BY YEAR ===")
    print(pd.crosstab(
        collisions["year"],
        collisions["severity"]
    ).to_string())

    print("\n=== INJURY STATUS PERCENTAGES BY YEAR ===")
    print(pd.crosstab(
        collisions["year"],
        collisions["injury_status"],
        normalize="index"
    ).mul(100).round(2).to_string())

    print("\n=== HOURLY COUNTS BY YEAR ===")
    print(pd.crosstab(
        collisions["year"],
        collisions["hour"]
    ).reindex(
        columns=range(24), fill_value=0
    ).to_string())

    study = collisions[
        collisions["year"].between(2024, 2025)
    ]

    print("\n=== 2024-2025 COLLISIONS ===")
    print(len(study))

    print("\n=== STUDY PERIOD SEVERITY ===")
    print(study["severity"].value_counts())

    print("\n=== STUDY PERIOD INJURY STATUS ===")
    print(study["injury_status"].value_counts())

    print("\n=== INJURY STATUS PERCENTAGES BY HOUR ===")
    print(pd.crosstab(
        study["hour"],
        study["injury_status"],
        normalize="index"
    ).mul(100).round(2).to_string())

    print(f"\nSaved to {OUTPUT}")


if __name__ == "__main__":
    main()
