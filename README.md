# 🏠 House Price Prediction Web App

A full-stack ML app that predicts house prices using a **Linear Regression** model trained with scikit-learn, served via **Flask**, and consumed by a **React** frontend.

## Project Structure

```
house-price-app/
├── backend/
│   ├── app.py              # Flask API with /predict endpoint
│   ├── train_model.py      # Trains and saves model.pkl
│   ├── requirements.txt
│   └── model.pkl           # Generated after training
├── frontend/
│   ├── src/
│   │   ├── App.jsx         # React form + result display
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── dataset/
│   └── house_prices.csv    # Sample dataset (30 rows)
└── README.md
```

## Features

- **Inputs:** number of rooms, size (sqft), location (suburb/city/downtown)
- **Output:** predicted house price (USD)
- Linear Regression model trained on the included CSV
- Model persisted as `model.pkl` (auto-trained on first run if missing)
- CORS-enabled Flask API
- Clean React UI with form validation and loading states

## Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

# (Optional) Train the model explicitly — otherwise app.py trains on first run
python train_model.py

# Start Flask on http://localhost:5000
python app.py
```

### API

**POST** `/predict`

Request:
```json
{ "rooms": 3, "size": 1500, "location": 2 }
```

Response:
```json
{ "predicted_price": 268432.11, "inputs": { "rooms": 3, "size": 1500, "location": 2 } }
```

`location` accepts `1` (suburb), `2` (city), `3` (downtown), or the string equivalents.

## Frontend Setup

```bash
cd frontend
npm install
npm run dev      # http://localhost:5173
```

Make sure the Flask backend is running on port 5000 before submitting the form.

## Dataset

`dataset/house_prices.csv` — 30 sample rows with columns: `rooms`, `size`, `location` (1–3), `price`. Replace with your own data and re-run `python train_model.py` to retrain.
