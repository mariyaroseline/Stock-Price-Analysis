from sklearn.linear_model import LinearRegression

def train_model(df):
    features = ["lag_1", "lag_2", "ma_7", "ma_30"]
    target = "Close"

    X = df[features]
    y = df[target]

    # Time-based split
    split_index = int(len(df) * 0.8)
    X_train, X_test = X[:split_index], X[split_index:]
    y_train, y_test = y[:split_index], y[split_index:]

    # Train
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Predict
    y_pred = model.predict(X_test)

    return model, X_test, y_test, y_pred