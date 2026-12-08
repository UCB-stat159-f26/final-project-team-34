"""Reusable temporal analysis functions for BPD datasets."""

import pandas as pd

TIMEZONE = "America/Los_Angeles"

# Narrowly defined traffic-related calls.
# Excludes CFS T - Traffic Stop and property-crime calls.
TRAFFIC_CALL_TYPES = {
    "CFS 23103 - Reckless Vehicle",
    "CFS 23109 - Exhibition of Speed",
    "CFS 23152 - DUI",
    "CFS TRFHAZ - Traffic Hazard",
    "CFS VCVIO - Vehicle Violation",
}


def parse_local_dates(values, source_timezone="UTC"):
    """Convert timestamps to Berkeley local calendar time.

    Parameters
    ----------
    values : pandas.Series
        Timestamp strings or datetime values.
    source_timezone : str
        Timezone of naive timestamps.

    Returns
    -------
    pandas.Series
        Timezone-aware datetimes in America/Los_Angeles.
    """
    dates = pd.to_datetime(values, errors="coerce")

    if dates.dt.tz is None:
        dates = dates.dt.tz_localize(
            source_timezone,
            ambiguous="NaT",
            nonexistent="NaT"
        )

    return dates.dt.tz_convert(TIMEZONE)


def prepare_vehicle_stops(df, newer=False):
    """Standardize and deduplicate BPD vehicle-stop events.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw Stop Data records.
    newer : bool
        Whether the 2024 schema is being used.

    Returns
    -------
    pandas.DataFrame
        One row per unique vehicle-stop event, with local dates.
    """
    if newer:
        required = [
            "LEA_Record_ID", "StopDate", "StopTime",
            "TypeOfStopDesc"
        ]
        missing = set(required) - set(df.columns)
        if missing:
            raise ValueError(f"Missing columns: {sorted(missing)}")

        work = df.loc[
            df["TypeOfStopDesc"].eq("Vehicular Stop")
        ].copy()

        timestamp = (
            work["StopDate"].astype("string")
            + " "
            + work["StopTime"].astype("string")
        )
        # StopDate and StopTime are Berkeley local clock times.
        local_dates = pd.to_datetime(
            timestamp, format="%m/%d/%Y %H:%M:%S",
            errors="coerce"
        )
        work["date"] = local_dates.dt.tz_localize(
            TIMEZONE, ambiguous="NaT", nonexistent="NaT"
        )
        id_col = "LEA_Record_ID"

    else:
        required = [
            "LEA_RecordID", "DateTimeOfStop", "TypeOfStop"
        ]
        missing = set(required) - set(df.columns)
        if missing:
            raise ValueError(f"Missing columns: {sorted(missing)}")

        work = df.loc[df["TypeOfStop"].eq("Vehicle")].copy()

        work["date"] = pd.to_datetime(
            work["DateTimeOfStop"], errors="coerce", utc=True
        ).dt.tz_convert(TIMEZONE)
        id_col = "LEA_RecordID"

    work = work.dropna(subset=["date", id_col])
    work = work.drop_duplicates(subset=[id_col])

    return work[["date", id_col]].rename(
        columns={id_col: "event_id"}
    )


def prepare_collisions(df):
    """Prepare individual collision records using Berkeley time.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw BPD Collision Data.

    Returns
    -------
    pandas.DataFrame
        Valid collision events with local timestamps.
    """
    required = {"DateTime", "ObjectId"}
    if not required.issubset(df.columns):
        raise ValueError(f"Missing columns: {required - set(df.columns)}")

    work = df[["DateTime", "ObjectId"]].copy()

    work["date"] = pd.to_datetime(
        work["DateTime"], errors="coerce", utc=True
    ).dt.tz_convert(TIMEZONE)

    work = work.dropna(subset=["date", "ObjectId"])
    work = work.drop_duplicates(subset="ObjectId")

    return work[["date", "ObjectId"]].rename(
        columns={"ObjectId": "event_id"}
    )


def prepare_traffic_calls(df):
    """Select public-initiated, traffic-related service calls.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw Calls for Service data.

    Returns
    -------
    pandas.DataFrame
        Selected traffic calls with local timestamps.
    """
    required = {
        "Incident_Number", "CreateDatetime",
        "Call_Type", "Source"
    }
    if not required.issubset(df.columns):
        raise ValueError(f"Missing columns: {required - set(df.columns)}")

    work = df.loc[
        df["Call_Type"].isin(TRAFFIC_CALL_TYPES)
        & ~df["Source"].isin([
            "Officer Initiated", "On View", "Traffic Stop"
        ])
        & df["Source"].notna()
    ].copy()

    work["date"] = pd.to_datetime(
        work["CreateDatetime"], errors="coerce", utc=True
    ).dt.tz_convert(TIMEZONE)

    work = work.dropna(subset=["date", "Incident_Number"])
    work = work.drop_duplicates(subset="Incident_Number")

    return work[["date", "Incident_Number", "Call_Type"]].rename(
        columns={"Incident_Number": "event_id"}
    )


def monthly_counts(df, start="2021-01", end="2022-12"):
    """Count events for every month in an inclusive date range.

    Parameters
    ----------
    df : pandas.DataFrame
        Event-level data with a timezone-aware `date` column.
    start : str
        First month, formatted YYYY-MM.
    end : str
        Last month, formatted YYYY-MM.

    Returns
    -------
    pandas.Series
        Monthly event counts, including months with zero events
        within the explicitly selected observation period.
    """
    if "date" not in df.columns:
        raise ValueError("DataFrame needs a 'date' column")

    months = pd.period_range(start, end, freq="M")

    if len(months) == 0:
        raise ValueError("Invalid month range")

    dates = df["date"].dt.tz_localize(None)
    observed = dates.dt.to_period("M").value_counts()

    counts = observed.reindex(months, fill_value=0)
    counts.index.name = "month"
    counts.name = "count"

    return counts.sort_index()


def align_monthly(left, right, left_name, right_name):
    """Align two monthly count series for comparisons.

    Parameters
    ----------
    left, right : pandas.Series
        Monthly counts indexed by pandas PeriodIndex.
    left_name, right_name : str
        Output column names.

    Returns
    -------
    pandas.DataFrame
        Joined monthly counts on common months.
    """
    result = pd.concat(
        [left.rename(left_name), right.rename(right_name)],
        axis=1,
        join="inner"
    )

    return result.dropna().sort_index()
