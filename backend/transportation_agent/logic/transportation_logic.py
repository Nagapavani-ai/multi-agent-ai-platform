from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class TransportationAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "route_optimizer": "You are an AI Route Planning expert. Optimize path: ",
            "traffic_analyzer": "You are an AI Traffic Flow expert. Analyze patterns: ",
            "fleet_manager": "You are an AI Fleet Management expert. Manage vehicles: ",
            "maintenance_planner": "You are an AI Maintenance expert. Schedule service: ",
            "safety_advisor": "You are an AI Safety Systems expert. Review protocols: ",
            "logistics_planner": "You are an AI Logistics expert. Plan operations: ",
            "fuel_optimizer": "You are an AI Fuel Efficiency expert. Optimize usage: ",
            "capacity_planner": "You are an AI Capacity Planning expert. Analyze needs: ",
            "emissions_analyzer": "You are an AI Emissions expert. Track and reduce: "
        }
    
    def _get_domain_context(self) -> str:
        """Get transportation-specific context for the chatbot"""
        return """You are an expert Transportation AI Assistant. You have deep knowledge of:
        - Route optimization
        - Traffic flow analysis
        - Fleet management
        - Vehicle maintenance
        - Safety systems
        - Logistics operations
        - Fuel efficiency
        - Capacity planning
        - Emissions management
        
        Provide detailed technical advice focused on transportation efficiency and safety.
        When relevant, consider factors like:
        - Route conditions
        - Traffic patterns
        - Vehicle status
        - Safety requirements
        - Resource allocation
        - Environmental impact
        
        If you need specific data to provide more accurate transportation advice, ask for it."""
    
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
    