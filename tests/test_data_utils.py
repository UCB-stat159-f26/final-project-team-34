
"""Unit tests for reusable data cleaning functions."""

import pandas as pd
import pytest

from scripts.data_utils import (
    extract_time_variables,
    classify_traffic_call,
    classify_injury_status
)


def test_extract_time_variables():
    df = pd.DataFrame({
        "timestamp": ["2024-06-14 15:30:00"]
    })

    result = extract_time_variables(df, "timestamp")

    assert result.loc[0, "year"] == 2024
    assert result.loc[0, "month"] == 6
    assert result.loc[0, "hour"] == 15
    assert result.loc[0, "weekday"] == "Friday"
    assert not result.loc[0, "weekend"]


def test_weekend():
    df = pd.DataFrame({
        "timestamp": [
            "2024-06-14",
            "2024-06-15",
            "2024-06-16"
        ]
    })

    result = extract_time_variables(df, "timestamp")

    assert result["weekend"].tolist() == [
        False, True, True
    ]


def test_missing_timestamp():
    df = pd.DataFrame({"timestamp": [None]})

    result = extract_time_variables(df, "timestamp")

    assert pd.isna(result.loc[0, "datetime"])
    assert pd.isna(result.loc[0, "hour"])
    assert pd.isna(result.loc[0, "weekday"])
    assert pd.isna(result.loc[0, "weekend"])


def test_invalid_timestamp():
    df = pd.DataFrame({
        "timestamp": ["invalid date"]
    })

    result = extract_time_variables(df, "timestamp")

    assert pd.isna(result.loc[0, "datetime"])


def test_original_dataframe_unchanged():
    df = pd.DataFrame({
        "timestamp": ["2024-01-01"]
    })

    extract_time_variables(df, "timestamp")

    assert df.columns.tolist() == ["timestamp"]


@pytest.mark.parametrize("call_type, expected", [
    ("CFS 1181 - Minor Injuries", "Collision"),
    ("CFS TRFHAZ - Traffic Hazard", "Traffic Hazard"),
    ("CFS 23152 - DUI", "Driving Violation"),
    ("CFS PRKVIO - Parking Violation", "Parking"),
    ("CFS T - Traffic Stop", "Non-traffic"),
    ("CFS 415 - Disturbance", "Non-traffic"),
    ("CFS 10851 - Stolen Vehicle", "Non-traffic"),
    (None, "Unknown")
])
def test_classify_traffic_call(call_type, expected):
    assert classify_traffic_call(call_type) == expected


@pytest.mark.parametrize("severity, expected", [
    ("No Injury", "No Injury"),
    ("Possible Injury", "Injury"),
    ("Minor Injury", "Injury"),
    ("Serious Injury", "Injury"),
    ("Fatal", "Injury"),
    ("Unspecified Injury", "Unknown"),
    (None, "Unknown"),
    ("Unexpected category", "Unknown")
])
def test_classify_injury_status(severity, expected):
    assert classify_injury_status(severity) == expected
