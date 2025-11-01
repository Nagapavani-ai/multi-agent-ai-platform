from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import importlib
from common.utils import setup_logger, validate_request, format_error_response

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Initialize logger
logger = setup_logger('telecommunications_agent')

# Dynamically load agent class from logic module
logic_mod = importlib.import_module('logic.telecommunications_logic')
agent_cls = next((v for k, v in vars(logic_mod).items() if isinstance(v, type) and k.endswith('Agent') and getattr(v,'__module__','')==logic_mod.__name__), None)
if agent_cls is None:
    raise ImportError('No Agent class found in logic.telecommunications_logic')
agent = agent_cls()

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "telecommunications-agent"})

@app.route('/process', methods=['POST'])
def process_request():
    try:
        data = request.get_json()
        
        # Validate request
        error = validate_request(data, ['query', 'agent_type'])
        if error:
            return jsonify(format_error_response(error)), 400
            
        # Process request through agent
        response = agent.process_request(data)
        return jsonify(response)
        
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return jsonify(format_error_response(str(e))), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5004))
    app.run(host='0.0.0.0', port=port)