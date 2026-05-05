def create_features(df):
    df = df.copy()

    # Lag features
    df["lag_1"] = df["Close"].shift(1)
    df["lag_2"] = df["Close"].shift(2)

    # Moving averages
    df["ma_7"] = df["Close"].rolling(window=7).mean()
    df["ma_30"] = df["Close"].rolling(window=30).mean()

    # Daily returns
    df["return"] = df["Close"].pct_change()

    return df