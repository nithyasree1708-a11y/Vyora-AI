from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import random
import os

app = Flask(__name__)
CORS(app)
# Frontend pages folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAGES_DIR = os.path.join(BASE_DIR, "frontend", "pages")
@app.route("/pages/<path:filename>")
def serve_pages(filename):
    return send_from_directory(
        os.path.join(BASE_DIR, "frontend", "pages"),
        filename
    )
# Serve CSS files
@app.route("/css/<path:filename>")
def serve_css(filename):
    css_dir = os.path.join(BASE_DIR, "frontend", "css")
    return send_from_directory(css_dir, filename)
@app.route("/")
def home():
    return jsonify({
        "message": "VYORA AI Finance Intelligence API",
        "status": "online"
    })
@app.route("/pages/<page>")
def serve_page(page):
    return send_from_directory(
        "../frontend/pages",
        page
    )

@app.route("/api/dashboard")
def dashboard():
    return jsonify({
        "total_assets": 1250000,
        "monthly_income": 85000,
        "monthly_expenses": 52000,
        "savings": 33000,
        "risk_score": 28,
        "market_status": "Stable"
    })


@app.route("/api/market")
def market():
    stocks = [
        {"symbol": "RELIANCE", "price": 1465.20, "change": 1.25},
        {"symbol": "TCS", "price": 3250.50, "change": -0.45},
        {"symbol": "INFY", "price": 1580.30, "change": 2.10},
        {"symbol": "HDFCBANK", "price": 1760.80, "change": 0.85},
        {"symbol": "ICICIBANK", "price": 1290.40, "change": -0.25}
    ]

    return jsonify(stocks)


@app.route("/api/forecast")
def forecast():
    values = [100, 105, 108, 112, 115, 119]

    future = [
        round(values[-1] * (1 + random.uniform(-0.03, 0.05)), 2)
        for _ in range(5)
    ]

    return jsonify({
        "historical": values,
        "predicted": future,
        "note": "Illustrative demo forecast"
    })


@app.route("/api/fraud", methods=["POST"])
def fraud():
    data = request.get_json() or {}

    amount = float(data.get("amount", 0))
    location = data.get("location", "Unknown")
    risk = "High" if amount > 50000 else "Low"

    return jsonify({
        "amount": amount,
        "location": location,
        "risk": risk,
        "message": "Demo rule-based assessment"
    })


@app.route("/api/assistant", methods=["POST"])
def assistant():
    data = request.get_json() or {}
    question = data.get("question", "")

    if not question.strip():
        return jsonify({"reply": "Please enter a question."}), 400

    reply = (
        "VYORA AI Demo Assistant: Your question was received. "
        "This demo can provide general financial explanations, "
        "but it does not provide personalized financial advice."
    )

    return jsonify({"reply": reply})


@app.route("/api/decision")
def decision():
    return jsonify({
        "recommendation": "Review your savings and risk exposure",
        "risk": "Moderate",
        "confidence": 75,
        "basis": "Illustrative demo indicators"
    })

@app.route("/api/finance/status")
def finance_status():
    return jsonify({
        "status": "online",
        "message": "Finance backend connected"
    })

@app.route("/api/credit/status")
def credit_status():
    return jsonify({
        "status": "online",
        "message": "Credit Analysis backend connected"
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)