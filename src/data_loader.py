import yfinance as yf
import pandas as pd


def load_data(symbol="RELIANCE.NS", period="2y"):
    df = yf.download(symbol, period=period)

    df.reset_index(inplace=True)

    #Fix MultiIndex issue
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    # Standardize column names
    df.columns = [str(col).strip() for col in df.columns]

    # Ensure Close exists
    if "Close" not in df.columns:
        raise ValueError(f"Expected 'Close' column, found: {df.columns}")

    df = df[["Date", "Close"]]

    return df