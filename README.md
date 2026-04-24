# 🛡 SpamShield v2 — AI Email Spam Detector

A full-stack machine learning web application that detects whether an email/message is **SPAM or SAFE** using **Multinomial Naive Bayes + TF-IDF**.

Built with a modern UI, Flask API backend, and real-time probability-based analysis.

---

## 🚀 Live Demo

🔗 Add your deployed link here (Render + Netlify)

---

## 📌 Features

* 🔍 Spam detection with probability scores
* 📊 Confidence & risk-level analysis
* 📄 PDF upload + text extraction (via PDF.js)
* ⚡ Real-time API-based predictions
* 🧠 ML model trained on real dataset (UCI SMS Spam Collection)
* 🖥 Modern responsive UI (dark themed)
* 🔁 Fallback heuristic scoring when API is offline

---

## 🧠 Machine Learning Details

| Component     | Description                             |
| ------------- | --------------------------------------- |
| Algorithm     | Multinomial Naive Bayes                 |
| Vectorization | TF-IDF (sublinear)                      |
| N-grams       | (1,2)                                   |
| Features      | 10,000 max                              |
| Dataset       | UCI SMS Spam Collection (5,574 samples) |
| Accuracy      | ~97%                                    |

---

## 🏗 Architecture

Frontend (HTML/CSS/JS)
⬇
Flask REST API
⬇
Preprocessing Pipeline
⬇
TF-IDF Vectorizer
⬇
Naive Bayes Model
⬇
Prediction Output (JSON)

---

## 📁 Project Structure

```
spamshield/
│
├── model/
│   └── spam_model.pkl        # Trained ML model
│
├── api/
│   └── app.py                # Flask backend
│
├── frontend/
│   └── index.html            # UI interface
│
├── data/
│   └── sms_spam.tsv          # Dataset
│
├── notebooks/
│   └── training.ipynb        # Model training
│
└── requirements.txt
```

---

## ⚙️ Installation & Setup (Local)

### 1. Clone Repository

```bash
git clone https://github.com/your-username/spamshield.git
cd spamshield
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Flask Server

```bash
python app.py
```

Server runs at:

```
http://127.0.0.1:5000
```

---

## 🌐 API Endpoints

### 🔹 POST /predict

**Request:**

```json
{
  "text": "Free money!!! Click now"
}
```

**Response:**

```json
{
  "spam_prob": 0.92,
  "safe_prob": 0.08,
  "verdict": "SPAM",
  "confidence": "High",
  "risk": "High"
}
```

---

### 🔹 GET /health

```json
{
  "status": "ok",
  "model": "Naive Bayes TF-IDF"
}
```

---

## 🧹 Preprocessing Steps

* Lowercasing text
* Replacing numbers → `NUM`
* Replacing URLs → `URL`
* Removing punctuation
* Normalizing whitespace

---

## 🌍 Deployment

### Backend (Render)

* Python environment
* Start command:

```bash
python app.py
```

### Frontend (Netlify)

* Upload HTML file
* Update API URL:

```js
const API = "https://your-backend-url.onrender.com";
```

---

## ⚠️ Limitations

* Model trained on SMS dataset (not full email dataset)
* Cannot detect highly sophisticated phishing
* Requires backend uptime (fallback used otherwise)

---

## 🔮 Future Improvements

* Deep learning (LSTM / Transformers)
* Email header analysis
* URL reputation checking
* Real-time inbox integration
* Multi-language support

---

## 👨‍💻 Author

**Somanshu Puri**
AI / ML Student

---

## 📜 License

This project is for educational purposes.

---

## 💡 Viva Questions (Important)

**Q1: Why Naive Bayes?**
→ Fast, works well for text classification, assumes feature independence.

**Q2: Why TF-IDF?**
→ Highlights important words, reduces impact of common words.

**Q3: What is overfitting?**
→ Model memorizes training data, fails on new data.

**Q4: Why probability output instead of just label?**
→ Gives confidence level and better decision-making.

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
