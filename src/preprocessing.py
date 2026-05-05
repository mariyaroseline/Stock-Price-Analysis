import pandas as pd

def clean_data(df):
    df = df.copy()

    if "Close" not in df.columns:
        raise ValueError("Column 'Close' not found in dataset")

    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")
    df = df.drop_duplicates()

    # Drop rows where Close is missing
    df = df.dropna(subset=["Close"])

    return df