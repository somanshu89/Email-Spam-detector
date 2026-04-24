# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import re
import string

app = Flask(__name__)
CORS(app)  # allows your HTML page to call this API

# Load the trained model once at startup
with open('spam_model.pkl', 'rb') as f:
    model = pickle.load(f)

def preprocess(text):
    text = text.lower()
    text = re.sub(r'\d+', 'NUM', text)
    text = re.sub(r'http\S+|www\S+', 'URL', text)
    text = re.sub(r'\b[A-Z]{2,}\b', 'CAPS', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = re.sub(r'\s+', ' ', text).strip()
    return text

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    text = data.get('text', '')

    if not text.strip():
        return jsonify({'error': 'No text provided'}), 400

    clean = preprocess(text)
    proba = model.predict_proba([clean])[0]

    spam_prob = round(float(proba[1]), 4)
    safe_prob = round(float(proba[0]), 4)
    verdict   = 'SPAM' if spam_prob > 0.60 else ('SAFE' if spam_prob < 0.40 else 'UNCERTAIN')

    return jsonify({
        'spam_prob':  spam_prob,
        'safe_prob':  safe_prob,
        'verdict':    verdict,
        'confidence': 'High' if abs(spam_prob - safe_prob) > 0.6 else 'Medium' if abs(spam_prob - safe_prob) > 0.3 else 'Low',
        'risk':       'High' if spam_prob >= 0.70 else ('Medium' if spam_prob >= 0.45 else 'Low')
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'model': 'Naive Bayes TF-IDF'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)