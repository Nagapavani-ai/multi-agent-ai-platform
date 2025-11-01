from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from logic.education_logic import get_learning_tip

app = Flask(__name__)
CORS(app)


@app.route("/education", methods=["POST"])
def education_agent():
    data = request.get_json() or {}
    query = data.get("query", "")
    result = get_learning_tip(query)
    return jsonify({"reply": result})


@app.route('/process', methods=['POST'])
def process():
    data = request.get_json() or {}
    query = data.get('query', '')
    result = get_learning_tip(query)
    return jsonify({"reply": result})


if __name__ == "__main__":
    port = int(os.getenv('PORT', 5002))
    host = os.getenv('HOST', '127.0.0.1')
    app.run(host=host, port=port, debug=True)