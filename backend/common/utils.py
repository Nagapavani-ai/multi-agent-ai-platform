import json
from typing import Dict, Any, Optional
import logging
from datetime import datetime

def safe_get_text(data: Dict[str, Any]) -> str:
    """Safely get text from request data"""
    if not data: return ''
    return str(data.get('query', '')).strip()

def setup_logger(name: str) -> logging.Logger:
    """Set up a logger for the agent"""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    handler = logging.StreamHandler()
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger

def validate_request(data: Dict[str, Any], required_fields: list) -> Optional[str]:
    """Validate that all required fields are present in the request"""
    missing_fields = [field for field in required_fields if field not in data]
    if missing_fields:
        return f"Missing required fields: {', '.join(missing_fields)}"
    return None

def format_error_response(message: str) -> Dict[str, Any]:
    """Format an error response"""
    return {
        "success": False,
        "error": message,
        "data": None,
        "timestamp": datetime.utcnow().isoformat()
    }

def format_success_response(data: Any) -> Dict[str, Any]:
    """Format a success response"""
    return {
        "success": True,
        "error": None,
        "data": data,
        "timestamp": datetime.utcnow().isoformat()
    }