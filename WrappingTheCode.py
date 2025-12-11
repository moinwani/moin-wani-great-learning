from flask import Flask, request, jsonify
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)

# Load your pre-trained model
model = None

def load_model():
    """Load the model from disk."""
    global model
    try:
        model = joblib.load("model.joblib")
        print("Model loaded successfully.")
    except FileNotFoundError:
        print("Error: model.joblib not found. Train the model first.")
    except Exception as e:
        print(f"Error loading model: {e}")

# Load the model on startup
load_model()

@app.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint."""
    return jsonify({"status": "ok"}), 200

@app.route("/predict", methods=["POST"])
def predict():
    """Handle prediction requests."""
    if model is None:
        return jsonify({"error": "Model not loaded. Train the model first."}), 500

    try:
        # Get features from the request
        data = request.get_json()
        if not data:
            return jsonify({"error": "Invalid input"}), 400

        # The order of features is important
        features = [
            data['sepal_length'],
            data['sepal_width'],
            data['petal_length'],
            data['petal_width']
        ]

        # Make prediction
        prediction = model.predict([features])[0]

        # Return prediction as JSON
        return jsonify({"prediction": prediction})

    except KeyError as e:
        return jsonify({"error": f"Missing feature: {e}"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
