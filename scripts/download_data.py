"""Download raw datasets from the Berkeley Police Transparency Hub."""

from pathlib import Path
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"

BASE_URL = "https://hub.arcgis.com/api/v3/datasets"

DATASETS = {
    "calls_for_service.csv": "3be134af40954e19a3d308779a65f175_0",
    "stop_data_2024_current.csv": "078f7d987228453ca30cf7a99311d8de_0",
    # Ken add Stop Data here if it uses the Hub API
}


STOP_URL = (
    "https://services7.arcgis.com/vIHhVXjE1ToSg0Fz/"
    "arcgis/rest/services/"
    "Berkeley_PD_Stop_Data_October_2020_Current/FeatureServer/0"
)

COLLISION_URL = (
    "https://services7.arcgis.com/vIHhVXjE1ToSg0Fz/"
    "arcgis/rest/services/"
    "Collision_Data_(2011_to_Current)/FeatureServer/0"
)


def download_dataset(filename, dataset_id):
    """Download an ArcGIS Hub CSV without overwriting existing data."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    destination = RAW_DIR / filename

    if destination.exists():
        print(f"Skipping {filename}: file already exists.")
        return destination

    url = f"{BASE_URL}/{dataset_id}/downloads/data"

    params = {
        "format": "csv",
        "spatialRefId": 4326,
        "where": "1=1"
    }

    print(f"Downloading {filename}...")

    response = requests.get(url, params=params, timeout=300)
    response.raise_for_status()

    temporary = destination.with_suffix(".tmp")

    try:
        temporary.write_bytes(response.content)

        preview = pd.read_csv(temporary, nrows=5)

        if len(preview.columns) < 2 or preview.empty:
            raise ValueError("Downloaded file is not a valid dataset.")

        temporary.replace(destination)

    finally:
        temporary.unlink(missing_ok=True)

    print(f"Saved to {destination}")
    return destination


def request_json(url, params):
    """Request ArcGIS JSON and raise an error if the request fails."""
    response = requests.get(url, params=params, timeout=120)
    response.raise_for_status()

    data = response.json()

    if "error" in data:
        raise RuntimeError(data["error"])

    return data


def get_feature_records(url):
    """Retrieve all records from an ArcGIS Feature Service in batches."""
    metadata = request_json(url, {"f": "json"})
    batch_size = metadata["maxRecordCount"]
    object_id = metadata["objectIdField"]

    query_url = f"{url}/query"

    count = request_json(query_url, {
        "where": "1=1",
        "returnCountOnly": "true",
        "f": "json"
    })["count"]

    records = []

    for offset in range(0, count, batch_size):
        data = request_json(query_url, {
            "where": "1=1",
            "outFields": "*",
            "returnGeometry": "true",
            "outSR": 4326,
            "orderByFields": f"{object_id} ASC",
            "resultOffset": offset,
            "resultRecordCount": batch_size,
            "f": "json"
        })

        for feature in data["features"]:
            record = feature["attributes"].copy()
            geometry = feature.get("geometry") or {}

            record["x"] = geometry.get("x")
            record["y"] = geometry.get("y")

            records.append(record)

        print(f"Retrieved {len(records):,} of {count:,} records")

    df = pd.DataFrame(records)

    if len(df) != count:
        raise ValueError("Downloaded record count does not match source.")

    if df[object_id].duplicated().any():
        raise ValueError("Duplicate object IDs detected.")

    return df, metadata


def download_feature_service(filename, url):
    """Download Feature Service records and export them as a CSV."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    destination = RAW_DIR / filename

    if destination.exists():
        print(f"Skipping {filename}: file already exists.")
        return destination

    print(f"Downloading {filename}...")

    df, metadata = get_feature_records(url)

    # Convert ArcGIS millisecond timestamps into readable UTC timestamps.
    for field in metadata["fields"]:
        if field["type"] == "esriFieldTypeDate":
            column = field["name"]

            df[column] = pd.to_datetime(
                df[column],
                unit="ms",
                utc=True,
                errors="coerce"
            ).dt.strftime("%Y/%m/%d %H:%M:%S+00")

    # Match the column names used in the original CSV export.
    aliases = {
        field["name"]: field["alias"]
        for field in metadata["fields"]
    }

    df = df.rename(columns=aliases)

    temporary = destination.with_suffix(".tmp")

    try:
        df.to_csv(temporary, index=False)
        temporary.replace(destination)

    finally:
        temporary.unlink(missing_ok=True)

    print(f"Saved to {destination}")
    return destination


def main():
    """Download all configured raw datasets."""
    for filename, dataset_id in DATASETS.items():
        download_dataset(filename, dataset_id)

    download_feature_service("collision_data.csv", COLLISION_URL)
    download_feature_service("stop_data.csv", STOP_URL)


if __name__ == "__main__":
    main()