from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from logic.finance_logic import get_financial_advice

app = Flask(__name__)
CORS(app)


@app.route("/finance", methods=["POST"])
def finance_agent():
    data = request.get_json() or {}
    query = data.get("query", "")
    result = get_financial_advice(query)
    return jsonify({"reply": result})


@app.route('/process', methods=['POST'])
def process():
    """Compatibility endpoint for gateway proxy which posts to /process
    Accepts the same JSON payload and returns the same reply structure.
    """
    data = request.get_json() or {}
    # gateway forwards the original payload; keep behavior identical
    query = data.get("query", "")
    result = get_financial_advice(query)
    return jsonify({"reply": result})


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5003))  # Finance agent port
    host = os.getenv("HOST", "127.0.0.1")
    app.run(host=host, port=port, debug=True)