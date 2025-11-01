from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class AgricultureAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            "crop_predictor": "You are an AI Crop Prediction expert. Analyze the following data and predict crop yield: ",
            "soil_analyzer": "You are an AI Soil Analysis expert. Analyze the following soil data: ",
            "weather_advisor": "You are an AI Weather Advisory expert. Analyze the following weather patterns: ",
            "fertilizer_recommender": "You are an AI Fertilizer expert. Recommend fertilizers based on: ",
            "pest_detection": "You are an AI Pest Detection expert. Analyze the following pest data: ",
            "market_price_tracker": "You are an AI Market Analysis expert. Analyze the following market data: ",
            "irrigation_planner": "You are an AI Irrigation expert. Plan irrigation based on: ",
            "farm_expense_tracker": "You are an AI Farm Finance expert. Analyze the following expenses: ",
            "harvest_scheduler": "You are an AI Harvest Planning expert. Recommend harvest timing based on: "
        }
        
    def _get_domain_context(self) -> str:
        """Get agriculture-specific context for the chatbot"""
        return """You are an expert Agricultural AI Assistant. You have deep knowledge of:
        - Crop management and yield optimization
        - Soil analysis and improvement
        - Weather patterns and their impact on farming
        - Fertilizers and pest control
        - Agricultural market trends and pricing
        - Irrigation systems and water management
        - Farm financial management
        - Harvest timing and techniques
        
        Provide detailed, practical advice based on agricultural science and current best practices. 
        When relevant, consider factors like:
        - Local weather conditions
        - Soil type and quality
        - Crop seasonality
        - Market conditions
        - Sustainable farming practices
        
        If you need specific data to provide more accurate advice, ask for it."""
    
    def process_request(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        try:
            query = request_data.get('query', '')
            agent_type = request_data.get('agent_type', '')
            
            if not query or not agent_type:
                return self._format_response("Missing query or agent type", success=False)
            
            if agent_type not in self.agent_prompts:
                return self._format_response(f"Unknown agent type: {agent_type}", success=False)
            
            # Prepare the prompt for OpenAI
            prompt = self.agent_prompts[agent_type]
            messages = [
                {"role": "system", "content": prompt},
                {"role": "user", "content": query}
            ]
            
            # Get response from OpenAI
            response = self._call_openai(messages)
            
            return self._format_response(response)
            
        except Exception as e:
            return self.handle_error(e)