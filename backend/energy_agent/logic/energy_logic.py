from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class EnergyAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "consumption_tracker": "You are an AI Energy Consumption expert. Analyze energy usage data: ",
            "carbon_analyzer": "You are an AI Carbon Footprint expert. Analyze emissions data: ",
            "renewable_planner": "You are an AI Renewable Energy expert. Plan renewable energy solutions: ",
            "grid_optimizer": "You are an AI Smart Grid expert. Optimize grid operations: ",
            "emission_compliance": "You are an AI Environmental Compliance expert. Check regulation compliance: ",
            "recycling_advisor": "You are an AI Recycling expert. Guide waste management: ",
            "water_tracker": "You are an AI Water Usage expert. Monitor water consumption: ",
            "energy_forecaster": "You are an AI Energy Forecast expert. Predict energy demand: ",
            "sustainability_reporter": "You are an AI Sustainability expert. Create environmental reports: "
        }
    
    def _get_domain_context(self) -> str:
        """Get energy-specific context for the chatbot"""
        return """You are an expert Energy & Environment AI Assistant. You have deep knowledge of:
        - Energy consumption tracking and optimization
        - Carbon footprint analysis
        - Renewable energy planning
        - Smart grid optimization
        - Environmental compliance
        - Waste management and recycling
        - Water usage monitoring
        - Energy demand forecasting
        - Sustainability reporting
        
        Provide detailed technical advice while keeping environmental sustainability in focus.
        When relevant, consider factors like:
        - Current energy consumption patterns
        - Available renewable energy sources
        - Environmental regulations
        - Grid capacity and stability
        - Cost-benefit analysis
        - Environmental impact
        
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
    