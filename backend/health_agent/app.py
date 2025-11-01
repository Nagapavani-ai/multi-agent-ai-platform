from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from logic.health_logic import analyze_health

app = Flask(__name__)
CORS(app)


@app.route("/", methods=["GET"])
def home():
    return "Health Agent is running. Try GET /status or POST /health"


@app.route("/status", methods=["GET"])
def status():
    return jsonify({"service": "Health Agent", "status": "running"})


@app.route("/health", methods=["POST"])
def health_agent():
    data = request.get_json() or {}
    query = data.get("query", "")
    result = analyze_health(query)
    return jsonify({"reply": result})


@app.route('/process', methods=['POST'])
def process():
    """Compatibility endpoint for gateway proxy which posts to /process"""
    data = request.get_json() or {}
    query = data.get("query", "")
    result = analyze_health(query)
    return jsonify({"reply": result})


if __name__ == "__main__":
    port = int(os.getenv('PORT', 5001))
    host = os.getenv('HOST', '127.0.0.1')
    app.run(host=host, port=port, debug=True)