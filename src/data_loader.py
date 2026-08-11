import pandas as pd
from pathlib import Path

REQUIRED_COLUMNS = [
    "Date",
    "Near_Month",
    "Far_Month",
    "Near_Volume",
    "Far_Volume",
]


def load_futures_data(file_path):
    """Load, validate, clean, and chronologically sort futures data."""
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    df = pd.read_csv(file_path)

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    numeric_columns = [
        "Near_Month",
        "Far_Month",
        "Near_Volume",
        "Far_Volume",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=REQUIRED_COLUMNS)
    df = df.drop_duplicates(subset="Date")
    df = df.sort_values("Date").reset_index(drop=True)

    return df


if __name__ == "__main__":
    data_path = Path(__file__).parent.parent / "data" / "sample_futures_data.csv"
    data = load_futures_data(data_path)

    print("Data loaded successfully!")
    print(f"Rows: {len(data)}")
    print("\nColumns:")
    print(data.columns.tolist())
    print("\nFirst 5 rows:")
    print(data.head())
