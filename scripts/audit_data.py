"""Inspect the available BPD datasets before analysis."""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
REPORT_DIR = ROOT / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

DATE_WORDS = ("date", "time", "timestamp", "occurred", "created")


def audit_csv(path):
    """Summarize one CSV's columns, missingness, and date candidates.

    Parameters
    ----------
    path : pathlib.Path
        Location of a local CSV file.

    Returns
    -------
    str
        Markdown summary of the dataset.
    """
    df = pd.read_csv(path, low_memory=False)

    output = [
        f"## {path.name}",
        f"- Rows: {len(df):,}",
        f"- Columns: {len(df.columns)}",
        f"- Duplicate full rows: {df.duplicated().sum():,}",
        "",
        "### Columns and missingness",
        ""
    ]

    for col in df.columns:
        missing = df[col].isna().mean() * 100
        output.append(
            f"- `{col}`: {df[col].dtype}, "
            f"{missing:.1f}% missing"
        )

    output.extend(["", "### Possible date columns", ""])

    candidates = [
        col for col in df.columns
        if any(word in col.lower() for word in DATE_WORDS)
    ]

    if not candidates:
        output.append("- No obvious date columns found")

    for col in candidates:
        values = df[col].dropna()
        output.append(f"**{col}**")
        output.append(
            f"- Sample values: {values.head(3).astype(str).tolist()}"
        )

        if values.empty:
            continue

        # Only parse likely date strings here.
        # Epoch timestamps require checking their units.
        if pd.api.types.is_numeric_dtype(values):
            output.append(
                "- Numeric timestamp: epoch units need verification"
            )
            continue

        parsed = pd.to_datetime(
            values.astype(str),
            errors="coerce",
            format="mixed",
            utc=True
        )

        if parsed.notna().sum():
            output.append(
                f"- Parseable range: "
                f"{parsed.min()} to {parsed.max()}"
            )

    return "\n".join(output)


def main():
    """Write the audit report for all locally available CSVs."""
    paths = sorted(DATA_DIR.rglob("*.csv"))

    # Avoid auditing our own processed outputs
    paths = [
        path for path in paths
        if "processed" not in path.parts
    ]

    if not paths:
        raise FileNotFoundError(
            "No CSV files found. Check data/raw or the "
            "existing download script."
        )

    sections = ["# BPD Dataset Audit", ""]

    for path in paths:
        print(f"Auditing {path}")
        sections.append(audit_csv(path))
        sections.append("")

    report = REPORT_DIR / "data_audit.md"
    report.write_text("\n".join(sections))
    print(f"Saved audit to {report}")


if __name__ == "__main__":
    main()
