import os
import joblib

from src.data_loader import load_data
from src.preprocessing import clean_data
from src.feature_engineering import create_features
from src.eda import run_eda
from src.database import insert_data
from src.model import train_model
from src.evaluate import evaluate_model

MODEL_PATH = "outputs/model.pkl"

def main():

    # Load data
    df = load_data(symbol="RELIANCE.NS", period="2y")

    # Clean data
    df = clean_data(df)

    # Feature engineering
    df = create_features(df)
    df = df.dropna()

    # Run EDA (plots + saved graphs)
    run_eda(df)

    # Store in MySQL
    insert_data(df)

    # Train model
    model, X_test, y_test, y_pred = train_model(df)

    # Evaluate model
    evaluate_model(y_test, y_pred)

    # Save model
    os.makedirs("outputs", exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print(f"Model saved at {MODEL_PATH}")


if __name__ == "__main__":
    main()