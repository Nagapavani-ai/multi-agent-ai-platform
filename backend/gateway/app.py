from flask import Flask, jsonify, request
from flask_cors import CORS
import requests, json, os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# Load configuration
CONFIG_PATH = os.path.join(os.path.dirname(__file__), 'config.json')
with open(CONFIG_PATH) as f:
    config = json.load(f)
    AGENTS = config.get('agents', {})

def get_agent_url(agent_config):
    """Construct the full URL for an agent"""
    host = agent_config.get('host', 'localhost')
    port = agent_config.get('port', 5000)
    base_url = agent_config.get('base_url', '')
    return f"http://{host}:{port}{base_url}"

@app.route('/', methods=['GET'])
def root():
    """Root endpoint with API documentation"""
    return jsonify({
        "status": "running",
        "service": "gateway",
        "endpoints": {
            "/health": "GET - Health check endpoint",
            "/api/<agent_name>": "POST - Send requests to specific agents"
        },
        "available_agents": list(AGENTS.keys())
    })

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "gateway"})

@app.route('/api/<agent_name>', methods=['POST'])
def proxy(agent_name):
    """Proxy requests to appropriate agent"""
    if agent_name not in AGENTS:
        return jsonify({'error': f'Unknown agent: {agent_name}'}), 404
    
    agent_config = AGENTS[agent_name]
    endpoint = get_agent_url(agent_config)
    
    try:
        resp = requests.post(
            f"{endpoint}/process",
            json=request.get_json(),
            timeout=10
        )
        return jsonify(resp.json())
    except requests.exceptions.ConnectionError:
        return jsonify({
            'error': 'failed to reach agent',
            'detail': f'Could not connect to {agent_name} agent'
        }), 502
    except Exception as e:
        return jsonify({
            'error': 'failed to process request',
            'detail': str(e)
        }), 500

@app.route('/api/<agent_name>/chat', methods=['POST'])
def chat(agent_name):
    """Handle chat requests"""
    if agent_name not in AGENTS:
        return jsonify({'error': f'Unknown agent: {agent_name}'}), 404
    
    agent_config = AGENTS[agent_name]
    endpoint = get_agent_url(agent_config)
    
    try:
        resp = requests.post(
            f"{endpoint}/chat",
            json=request.get_json(),
            timeout=30
        )
        return jsonify(resp.json())
    except requests.exceptions.ConnectionError:
        return jsonify({
            'error': 'failed to reach agent',
            'detail': f'Could not connect to {agent_name} agent'
        }), 502
    except Exception as e:
        return jsonify({
            'error': 'failed to process chat request',
            'detail': str(e)
        }), 500

if __name__ == '__main__':
    port = int(os.getenv('GATEWAY_PORT', 5000))
    app.run(host='127.0.0.1', port=port, debug=True)