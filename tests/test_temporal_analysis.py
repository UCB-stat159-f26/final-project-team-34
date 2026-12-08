"""Tests for BPD temporal analysis helpers."""

import pandas as pd

from scripts.temporal_analysis import (
    prepare_vehicle_stops,
    prepare_collisions,
    prepare_traffic_calls,
    monthly_counts,
    align_monthly,
)


def test_old_vehicle_stops_deduplicate():
    df = pd.DataFrame({
        "LEA_RecordID": ["A", "A", "B", "C"],
        "TypeOfStop": [
            "Vehicle", "Vehicle", "Vehicle", "Pedestrian"
        ],
        "DateTimeOfStop": [
            "2022-01-10 12:00:00+00",
            "2022-01-10 12:00:00+00",
            "2022-02-10 12:00:00+00",
            "2022-02-10 12:00:00+00",
        ],
    })

    result = prepare_vehicle_stops(df)

    assert len(result) == 2
    assert result["event_id"].nunique() == 2


def test_new_vehicle_stops():
    df = pd.DataFrame({
        "LEA_Record_ID": ["A", "B"],
        "StopDate": ["01/15/2024", "01/16/2024"],
        "StopTime": ["13:30:00", "14:30:00"],
        "TypeOfStopDesc": [
            "Vehicular Stop", "Pedestrian Stop"
        ],
    })

    result = prepare_vehicle_stops(df, newer=True)

    assert len(result) == 1
    assert result.iloc[0]["date"].year == 2024


def test_collision_dates():
    df = pd.DataFrame({
        "ObjectId": [1, 2],
        "DateTime": [
            "2022-01-02 03:00:00+00",
            None
        ],
    })

    result = prepare_collisions(df)

    assert len(result) == 1
    # UTC Jan 2 at 03:00 is Jan 1 in California
    assert result.iloc[0]["date"].day == 1


def test_traffic_call_filter():
    df = pd.DataFrame({
        "Incident_Number": ["A", "B", "C", "D"],
        "CreateDatetime": [
            "2022-01-01 18:00:00+00"
        ] * 4,
        "Call_Type": [
            "CFS TRFHAZ - Traffic Hazard",
            "CFS T - Traffic Stop",
            "CFS 23103 - Reckless Vehicle",
            "CFS 23152 - DUI",
        ],
        "Source": [
            "911 Call",
            "911 Call",
            "Officer Initiated",
            "Telephone"
        ],
    })

    result = prepare_traffic_calls(df)

    assert set(result["event_id"]) == {"A", "D"}


def test_monthly_counts_includes_zero_months():
    df = pd.DataFrame({
        "date": pd.to_datetime([
            "2022-01-10 12:00:00+00",
            "2022-01-15 12:00:00+00",
            "2022-03-01 12:00:00+00",
        ]).tz_convert("America/Los_Angeles")
    })

    result = monthly_counts(df, "2022-01", "2022-03")

    assert result.tolist() == [2, 0, 1]


def test_align_monthly():
    index = pd.period_range("2022-01", "2022-03", freq="M")
    left = pd.Series([5, 6, 7], index=index)
    right = pd.Series([8, 9, 10], index=index)

    result = align_monthly(
        left, right, "stops", "collisions"
    )

    assert result.shape == (3, 2)
    assert result.loc[pd.Period("2022-02"), "stops"] == 6
