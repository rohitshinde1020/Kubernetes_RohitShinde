from flask import Flask, jsonify
from datetime import datetime, timezone
import os

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Welcome to the Flask Backend API!"

@app.route("/api/status", methods=["GET"])
def status():
    return jsonify({
        "status": "success",
        "service": "Flask Backend",
        "message": "Backend is running successfully!",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", "5000"))
    )