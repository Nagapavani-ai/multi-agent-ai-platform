from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from datetime import datetime
import os
import base64
from common.utils import setup_logger, validate_request, format_error_response
import importlib

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Initialize logger
logger = setup_logger('agriculture_agent')

# Dynamic agent initialization
logic_mod = importlib.import_module('logic.agriculture_logic')
agent_cls = next((v for k, v in vars(logic_mod).items() if isinstance(v, type) and k.endswith('Agent') and getattr(v,'__module__','')==logic_mod.__name__), None)
if not agent_cls:
    raise ValueError("Could not find agent class in logic module")
agent = agent_cls()

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "agriculture-agent"})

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

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        
        # Validate request
        error = validate_request(data, ['user_id', 'message'])
        if error:
            return jsonify(format_error_response(error)), 400
        
        # Check rate limit
        if not agent.check_rate_limit(data['user_id']):
            return jsonify(format_error_response("Rate limit exceeded. Please wait a moment.")), 429

        # Add chat_id if not provided
        if 'chat_id' not in data:
            data['chat_id'] = f"{data['user_id']}_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"

        # Handle file attachment if present
        if 'file' in data:
            try:
                file_path = agent.handle_file_upload(data['chat_id'], data['file'])
                file_analysis = agent.analyze_file_content(file_path)
                data['message'] += f"\n\nAttached file analysis: {file_analysis}"
            except Exception as e:
                logger.error(f"File handling error: {str(e)}")
                return jsonify(format_error_response(f"File upload failed: {str(e)}")), 400

        # Set typing indicator
        agent.set_typing_status(data['chat_id'], True)
            
        # Process chat through agent
        response = agent.chat(data)

        # Clear typing indicator
        agent.set_typing_status(data['chat_id'], False)
        
        return jsonify(response)
        
    except Exception as e:
        logger.error(f"Error processing chat: {str(e)}")
        return jsonify(format_error_response(str(e))), 500

@app.route('/chat/history/<chat_id>', methods=['GET'])
def get_chat_history(chat_id):
    try:
        response = agent.get_chat_history(chat_id)
        return jsonify(response)
        
    except Exception as e:
        logger.error(f"Error retrieving chat history: {str(e)}")
        return jsonify(format_error_response(str(e))), 500

@app.route('/chat/typing/<chat_id>', methods=['GET'])
def get_typing_status(chat_id):
    """Get typing status for a chat session"""
    try:
        status = agent.get_typing_status(chat_id)
        return jsonify({"success": True, "data": status})
    except Exception as e:
        logger.error(f"Error getting typing status: {str(e)}")
        return jsonify(format_error_response(str(e))), 500

@app.route('/chat/upload/<chat_id>', methods=['POST'])
def upload_file(chat_id):
    """Handle file upload for chat"""
    try:
        if 'file' not in request.files:
            return jsonify(format_error_response("No file provided")), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify(format_error_response("No file selected")), 400

        # Convert file to base64 for processing
        file_content = base64.b64encode(file.read()).decode('utf-8')
        file_data = {
            'filename': file.filename,
            'content': file_content,
            'type': file.content_type
        }

        file_path = agent.handle_file_upload(chat_id, file_data)
        return jsonify({
            "success": True,
            "data": {
                "file_path": file_path,
                "filename": file.filename
            }
        })

    except Exception as e:
        logger.error(f"Error uploading file: {str(e)}")
        return jsonify(format_error_response(str(e))), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5001))
    app.run(host='0.0.0.0', port=port)