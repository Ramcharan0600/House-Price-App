# train_model.py
# Trains a Linear Regression model on the house prices dataset
# and saves it as model.pkl for the Flask API to use.

import os
import pickle
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

# Resolve paths relative to this file so it works from any CWD
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "dataset", "house_prices.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")


def main():
    # Load dataset
    df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(df)} rows from {DATA_PATH}")

    # Features: rooms, size (sqft), location (encoded 1=suburb, 2=city, 3=downtown)
    X = df[["rooms", "size", "location"]]
    y = df["price"]

    # Train / test split for a quick sanity check
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Train Linear Regression model
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Evaluate
    score = r2_score(y_test, model.predict(X_test))
    print(f"R^2 on test set: {score:.4f}")

    # Persist model
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    print(f"Model saved to {MODEL_PATH}")


if __name__ == "__main__":
    main()
