import { useState } from "react";
import axios from "axios";

// Backend API URL — change if your Flask runs elsewhere
const API_URL = "http://localhost:5000/predict";

export default function App() {
  // Form state — controlled inputs via hooks
  const [rooms, setRooms] = useState(3);
  const [size, setSize] = useState(1500);
  const [location, setLocation] = useState(2); // 1=suburb, 2=city, 3=downtown

  const [price, setPrice] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");
    setPrice(null);

    try {
      const res = await axios.post(API_URL, {
        rooms: Number(rooms),
        size: Number(size),
        location: Number(location),
      });
      setPrice(res.data.predicted_price);
    } catch (err) {
      setError(
        err.response?.data?.error ||
          "Failed to reach backend. Is Flask running on :5000?"
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <div className="card">
        <h1>🏠 House Price Predictor</h1>
        <p className="subtitle">
          Estimate a home's price using a Linear Regression model.
        </p>

        <form onSubmit={handleSubmit} className="form">
          <label>
            Number of Rooms
            <input
              type="number"
              min="1"
              max="10"
              value={rooms}
              onChange={(e) => setRooms(e.target.value)}
              required
            />
          </label>

          <label>
            Size (sqft)
            <input
              type="number"
              min="100"
              step="50"
              value={size}
              onChange={(e) => setSize(e.target.value)}
              required
            />
          </label>

          <label>
            Location
            <select
              value={location}
              onChange={(e) => setLocation(e.target.value)}
            >
              <option value={1}>Suburb</option>
              <option value={2}>City</option>
              <option value={3}>Downtown</option>
            </select>
          </label>

          <button type="submit" disabled={loading}>
            {loading ? "Predicting..." : "Predict Price"}
          </button>
        </form>

        {error && <div className="error">{error}</div>}

        {price !== null && (
          <div className="result">
            <div className="result-label">Estimated Price</div>
            <div className="result-value">
              ${price.toLocaleString(undefined, { maximumFractionDigits: 0 })}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
