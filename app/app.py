
from flask import Flask, jsonify

app = Flask(__name__)

items = [
    {"id": 1, "name": "Laptop", "price": 1200},
    {"id": 2, "name": "Phone", "price": 800},
    {"id": 3, "name": "Monitor", "price": 350},
]


@app.get("/")
def home():
    return jsonify({
        "application": "DevSecOps Test API",
        "version": "1.0.0",
        "status": "running"
    })


@app.get("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200


@app.get("/api/items")
def get_items():
    return jsonify(items), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
