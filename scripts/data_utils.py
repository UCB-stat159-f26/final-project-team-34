
"""Reusable data cleaning functions for Berkeley traffic analysis."""

import pandas as pd


WEEKDAYS = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
]

TRAFFIC_CALL_GROUPS = {
    "20002": "Collision",
    "1181": "Collision",
    "1182": "Collision",
    "1183": "Collision",
    "20001": "Collision",
    "1180": "Collision",
    "TRFHAZ": "Traffic Hazard",
    "23103": "Driving Violation",
    "VCVIO": "Driving Violation",
    "23152": "Driving Violation",
    "23109": "Driving Violation",
    "PRKVIO": "Parking",
    "1124": "Parking"
}


def extract_time_variables(df, datetime_col):
    """Derive calendar variables from a local datetime column.

    Parameters
    ----------
    df : pandas.DataFrame
        Input dataset.
    datetime_col : str
        Column containing Berkeley local timestamps.

    Returns
    -------
    pandas.DataFrame
        Copy of the input with standardized temporal variables.
    """
    result = df.copy()
    result["datetime"] = pd.to_datetime(
        result[datetime_col], errors="coerce"
    )
    dt = result["datetime"].dt

    result["date"] = dt.date
    result["year"] = dt.year.astype("Int64")
    result["month"] = dt.month.astype("Int64")
    result["hour"] = dt.hour.astype("Int64")
    result["weekday"] = pd.Categorical(
        dt.day_name(), categories=WEEKDAYS, ordered=True
    )
    result["weekend"] = (
        dt.day_of_week.astype("Int64") >= 5
    )

    return result


def classify_traffic_call(call_type):
    """Classify a call using its dispatch code.

    Returns a traffic category or 'Non-traffic' for calls
    outside the project's traffic-related definition.
    """
    if pd.isna(call_type):
        return "Unknown"

    code = str(call_type).split(" - ", 1)[0]
    code = code.removeprefix("CFS ").strip()

    return TRAFFIC_CALL_GROUPS.get(code, "Non-traffic")


def classify_injury_status(severity):
    """Classify recorded collision severity into injury status.

    Unspecified or unrecognized severity is retained as
    Unknown rather than assumed to indicate no injury.
    """
    if pd.isna(severity):
        return "Unknown"

    if severity == "No Injury":
        return "No Injury"

    if severity in {
        "Possible Injury", "Minor Injury",
        "Serious Injury", "Fatal"
    }:
        return "Injury"

    return "Unknown"
