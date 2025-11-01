from abc import ABC, abstractmethod
import os
from typing import Dict, Any, List, Optional
import openai
import json
import base64
from datetime import datetime, timedelta
import time
from pathlib import Path
from common.utils import safe_get_text

class BaseAgent(ABC):
    def __init__(self):
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        openai.api_key = self.openai_api_key
        self.conversation_history = {}
        self.typing_status = {}
        self.rate_limits = {}
        self.upload_dir = Path('uploads')
        
    @abstractmethod
    def process_request(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process the incoming request and return a response"""
        pass

    def chat(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """Handle chat interactions with context awareness"""
        try:
            user_id = request_data.get('user_id')
            message = request_data.get('message')
            chat_id = request_data.get('chat_id')

            if not user_id or not message:
                return self._format_response("Missing user_id or message", success=False)

            # Initialize or get conversation history
            if chat_id not in self.conversation_history:
                self.conversation_history[chat_id] = []

            # Add user message to history
            self.conversation_history[chat_id].append({
                "role": "user",
                "content": message,
                "timestamp": datetime.utcnow().isoformat()
            })

            # Prepare context for the AI
            context = self._get_domain_context()
            messages = [
                {"role": "system", "content": context},
                *[msg for msg in self.conversation_history[chat_id][-5:]]  # Last 5 messages for context
            ]

            # Get AI response
            response = self._call_openai(messages)

            # Add AI response to history
            self.conversation_history[chat_id].append({
                "role": "assistant",
                "content": response,
                "timestamp": datetime.utcnow().isoformat()
            })

            return self._format_response({
                "message": response,
                "chat_id": chat_id,
                "timestamp": datetime.utcnow().isoformat()
            })

        except Exception as e:
            return self.handle_error(e)

    @abstractmethod
    def _get_domain_context(self) -> str:
        """Get domain-specific context for the chatbot"""
        pass
    
    def _call_openai(self, messages: List[Dict[str, str]], temperature: float = 0.7) -> str:
        """Make a call to OpenAI API"""
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=messages,
                temperature=temperature
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error in OpenAI call: {str(e)}"
    
    def _format_response(self, content: Any, success: bool = True) -> Dict[str, Any]:
        """Format the response in a standard way"""
        return {
            "success": success,
            "data": content,
            "error": None if success else content,
            "timestamp": datetime.utcnow().isoformat()
        }
    
    def handle_error(self, error: Exception) -> Dict[str, Any]:
        """Handle any errors that occur during processing"""
        return self._format_response(f"Error: {str(error)}", success=False)

    def get_chat_history(self, chat_id: str) -> Dict[str, Any]:
        """Retrieve chat history for a specific chat session"""
        if chat_id not in self.conversation_history:
            return self._format_response("Chat history not found", success=False)
        
        return self._format_response({
            "chat_id": chat_id,
            "messages": self.conversation_history[chat_id]
        })

    def handle_file_upload(self, chat_id: str, file_data: Dict[str, Any]) -> str:
        """Handle file uploads in chat"""
        try:
            if not self.upload_dir.exists():
                self.upload_dir.mkdir(parents=True)

            filename = file_data.get('filename')
            content = file_data.get('content')  # Base64 encoded content
            file_type = file_data.get('type')

            if not all([filename, content, file_type]):
                raise ValueError("Missing file information")

            # Decode and save file
            file_content = base64.b64decode(content)
            file_path = self.upload_dir / f"{chat_id}_{filename}"
            
            with open(file_path, 'wb') as f:
                f.write(file_content)

            return str(file_path)

        except Exception as e:
            raise Exception(f"File upload failed: {str(e)}")

    def set_typing_status(self, chat_id: str, is_typing: bool) -> None:
        """Set typing status for a chat session"""
        self.typing_status[chat_id] = {
            'is_typing': is_typing,
            'timestamp': datetime.utcnow()
        }

    def get_typing_status(self, chat_id: str) -> Dict[str, Any]:
        """Get typing status for a chat session"""
        status = self.typing_status.get(chat_id, {})
        if status:
            # Clear typing status if it's more than 5 seconds old
            if datetime.utcnow() - status['timestamp'] > timedelta(seconds=5):
                status['is_typing'] = False
        return status

    def check_rate_limit(self, user_id: str) -> bool:
        """Check if user has exceeded rate limit (5 messages per minute)"""
        now = time.time()
        user_history = self.rate_limits.get(user_id, [])
        
        # Remove messages older than 1 minute
        user_history = [t for t in user_history if now - t < 60]
        self.rate_limits[user_id] = user_history

        # Check if user has sent too many messages
        if len(user_history) >= 5:
            return False

        # Add current message timestamp
        user_history.append(now)
        return True

    def analyze_file_content(self, file_path: str) -> str:
        """Analyze uploaded file content based on file type"""
        try:
            file_path = Path(file_path)
            if not file_path.exists():
                return "File not found"

            # Get file extension
            file_type = file_path.suffix.lower()

            # Read and analyze file based on type
            if file_type in ['.txt', '.csv', '.json']:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                return f"Analyzed file content: {content[:500]}..."  # First 500 chars
            elif file_type in ['.jpg', '.png', '.jpeg']:
                return "Image file detected. I can assist with image-related queries."
            elif file_type in ['.pdf', '.doc', '.docx']:
                return "Document file detected. I can help analyze the document contents."
            else:
                return f"Unsupported file type: {file_type}"

        except Exception as e:
            return f"Error analyzing file: {str(e)}"