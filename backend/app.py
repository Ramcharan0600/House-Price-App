# app.py
# Flask backend exposing /predict for house price prediction.

import os
import pickle
import numpy as np
from flask import Flask, request, jsonify
from flask_cors import CORS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes so React can call this API

# Auto-train the model on first run if pickle doesn't exist yet
if not os.path.exists(MODEL_PATH):
    print("model.pkl not found — training model now...")
    from train_model import main as train_main
    train_main()

# Load the trained model once at startup
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

LOCATION_MAP = {"suburb": 1, "city": 2, "downtown": 3}


@app.route("/")
def index():
    return jsonify({"status": "ok", "service": "house-price-predictor"})


@app.route("/predict", methods=["POST"])
def predict():
    """
    Expects JSON: { "rooms": int, "size": float, "location": int|string }
    location can be 1/2/3 or "suburb"/"city"/"downtown"
    Returns:    { "predicted_price": float }
    """
    try:
        data = request.get_json(force=True)

        rooms = float(data["rooms"])
        size = float(data["size"])
        loc_raw = data["location"]

        # Accept either numeric or string location
        if isinstance(loc_raw, str):
            location = LOCATION_MAP.get(loc_raw.lower())
            if location is None:
                return jsonify({"error": f"Unknown location '{loc_raw}'"}), 400
        else:
            location = int(loc_raw)

        # Build feature vector and predict
        features = np.array([[rooms, size, location]])
        prediction = float(model.predict(features)[0])

        return jsonify({
            "predicted_price": round(prediction, 2),
            "inputs": {"rooms": rooms, "size": size, "location": location},
        })

    except KeyError as e:
        return jsonify({"error": f"Missing field: {e.args[0]}"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
