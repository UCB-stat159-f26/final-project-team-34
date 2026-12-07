
"""Clean Berkeley Calls for Service data for temporal analysis."""

from pathlib import Path

import pandas as pd

from scripts.data_utils import (
    extract_time_variables,
    classify_traffic_call
)


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/raw/calls_for_service.csv"
OUTPUT = ROOT / "data/processed/calls_clean.csv"


def main():
    calls = pd.read_csv(INPUT, low_memory=False)

    print(f"Original records: {len(calls):,}")

    # Convert UTC timestamps to Berkeley local time.
    calls["local_datetime"] = pd.to_datetime(
        calls["CreateDatetime"],
        errors="coerce",
        utc=True
    ).dt.tz_convert("America/Los_Angeles")

    # Temporal analysis requires a valid timestamp.
    missing = calls["local_datetime"].isna().sum()
    print(f"Invalid or missing timestamps: {missing:,}")

    calls = calls.dropna(
        subset=["local_datetime"]
    ).copy()

    calls = extract_time_variables(
        calls, "local_datetime"
    )

    # Retain all calls but identify traffic-related incidents.
    calls["traffic_category"] = calls["Call_Type"].map(
        classify_traffic_call
    )

    calls["traffic_related"] = calls[
        "traffic_category"
    ].isin([
        "Collision",
        "Traffic Hazard",
        "Driving Violation",
        "Parking"
    ])

    # Preserve source information for comparisons with stops.
    calls["officer_initiated"] = (
        calls["Source"] == "Officer Initiated"
    ).astype("boolean")

    calls.loc[
        calls["Source"].isna(), "officer_initiated"
    ] = pd.NA

    calls["priority"] = (
        calls["Priority"]
        .str.strip()
        .replace({"Level": "Unknown", "": "Unknown"})
        .fillna("Unknown")
    )

    # Identify explicitly recorded non-Berkeley addresses.
    calls["non_berkeley_address"] = (
        calls["NonBerkeley_Address"].notna()
    )

    columns = [
        "Incident_Number",
        "datetime",
        "date",
        "year",
        "month",
        "hour",
        "weekday",
        "weekend",
        "Call_Type",
        "traffic_category",
        "traffic_related",
        "priority",
        "Source",
        "officer_initiated",
        "non_berkeley_address"
    ]

    calls = calls[columns]

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    calls.to_csv(OUTPUT, index=False)

    print(f"\nCleaned records: {len(calls):,}")

    print("\n=== TRAFFIC CATEGORIES ===")
    print(calls["traffic_category"].value_counts())

    traffic = calls[calls["traffic_related"]]

    print("\n=== TRAFFIC CALLS BY YEAR ===")
    print(traffic.groupby("year").size())

    print("\n=== TRAFFIC CALLS BY SOURCE ===")
    print(traffic["Source"].value_counts(dropna=False))

    print("\n=== TRAFFIC CALLS BY PRIORITY ===")
    print(traffic["priority"].value_counts())

    print("\n=== TRAFFIC CALLS WITH NON-BERKELEY ADDRESS ===")
    print(traffic["non_berkeley_address"].value_counts())

    study = traffic[traffic["year"].between(2024, 2025)]

    print("\n=== 2024-2025 TRAFFIC CALLS ===")
    print(len(study))

    print("\n=== STUDY PERIOD CATEGORY COUNTS ===")
    print(study["traffic_category"].value_counts())

    print(f"\nSaved to {OUTPUT}")


if __name__ == "__main__":
    main()
