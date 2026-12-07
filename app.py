from flask import Flask, request, jsonify
import pickle
import pandas as pd

app = Flask(__name__)

# Load ML Model
with open('credit_score_model.pkl', 'rb') as file:
    model = pickle.load(file)


@app.route('/')
def home():
    return "Credit Score Prediction API is Running!"


@app.route('/predict', methods=['POST'])
def predict():

    data = request.get_json(force=True)

    if data is None:
        return jsonify({"error": "Invalid JSON input"}), 400

    df = pd.DataFrame([data])

    prediction = model.predict(df)

    return jsonify({
    'prediction': str(prediction[0])
    })


if __name__ == '__main__':
    app.run(debug=True)