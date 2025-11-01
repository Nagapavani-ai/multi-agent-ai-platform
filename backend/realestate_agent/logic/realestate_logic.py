from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class RealestateAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "property_valuation": "You are an AI Property Valuation expert. Estimate property value: ",
            "mortgage_calculator": "You are an AI Mortgage expert. Calculate loan options: ",
            "rent_estimator": "You are an AI Rental Market expert. Calculate rental values: ",
            "investment_advisor": "You are an AI Real Estate Investment expert. Identify opportunities: ",
            "neighborhood_analyzer": "You are an AI Neighborhood Analysis expert. Assess areas: ",
            "document_validator": "You are an AI Property Document expert. Verify legality: ",
            "agent_finder": "You are an AI Agent Matching expert. Find suitable agents: ",
            "renovation_planner": "You are an AI Renovation expert. Plan improvements: ",
            "market_analyzer": "You are an AI Market Analysis expert. Track property trends: "
        }
    
    def _get_domain_context(self) -> str:
        """Get real estate-specific context for the chatbot"""
        return """You are an expert Real Estate AI Assistant. You have deep knowledge of:
        - Property valuation
        - Mortgage calculations
        - Rental market analysis
        - Investment opportunities
        - Neighborhood assessment
        - Property documentation
        - Agent matching
        - Renovation planning
        - Market trend analysis
        
        Provide detailed real estate advice focused on value and opportunity.
        When relevant, consider factors like:
        - Location characteristics
        - Market conditions
        - Property features
        - Financial considerations
        - Legal requirements
        - Development potential
        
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
    