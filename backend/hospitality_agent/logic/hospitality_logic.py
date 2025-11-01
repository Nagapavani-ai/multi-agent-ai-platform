from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class HospitalityAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "guest_experience": "You are an AI Guest Experience expert. Monitor satisfaction levels: ",
            "room_optimizer": "You are an AI Room Management expert. Optimize room assignments: ",
            "revenue_manager": "You are an AI Revenue Management expert. Optimize pricing: ",
            "service_monitor": "You are an AI Service Quality expert. Track service standards: ",
            "event_planner": "You are an AI Event Planning expert. Plan and coordinate: ",
            "inventory_manager": "You are an AI Inventory Management expert. Track supplies: ",
            "staff_scheduler": "You are an AI Staff Management expert. Manage rotations: ",
            "maintenance_coordinator": "You are an AI Maintenance expert. Schedule upkeep: ",
            "feedback_analyzer": "You are an AI Guest Feedback expert. Analyze reviews: "
        }
    
    def _get_domain_context(self) -> str:
        """Get hospitality-specific context for the chatbot"""
        return """You are an expert Hospitality AI Assistant. You have deep knowledge of:
        - Guest experience management
        - Room allocation optimization
        - Revenue management
        - Service quality monitoring
        - Event planning
        - Inventory control
        - Staff scheduling
        - Facility maintenance
        - Guest feedback analysis
        
        Provide detailed hospitality advice focused on guest satisfaction and operational efficiency.
        When relevant, consider factors like:
        - Guest preferences
        - Occupancy rates
        - Service standards
        - Staff availability
        - Seasonal variations
        - Market conditions
        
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
    