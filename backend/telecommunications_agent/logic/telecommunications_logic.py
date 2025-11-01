from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class TelecommunicationsAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "network_monitor": "You are an AI Network Management expert. Monitor performance: ",
            "bandwidth_optimizer": "You are an AI Bandwidth expert. Optimize allocation: ",
            "signal_analyzer": "You are an AI Signal Analysis expert. Check quality: ",
            "outage_predictor": "You are an AI Service Reliability expert. Predict issues: ",
            "support_bot": "You are an AI Technical Support expert. Solve problems: ",
            "usage_analyzer": "You are an AI Usage Pattern expert. Track consumption: ",
            "infrastructure_planner": "You are an AI Infrastructure expert. Plan deployment: ",
            "coverage_mapper": "You are an AI Network Coverage expert. Map areas: ",
            "spectrum_optimizer": "You are an AI Spectrum Management expert. Optimize usage: "
        }
    
    def _get_domain_context(self) -> str:
        """Get telecommunications-specific context for the chatbot"""
        return """You are an expert Telecommunications AI Assistant. You have deep knowledge of:
        - Network performance monitoring
        - Bandwidth optimization
        - Signal analysis
        - Service reliability
        - Technical support
        - Usage pattern analysis
        - Infrastructure planning
        - Coverage mapping
        - Spectrum management
        
        Provide detailed technical advice focused on network quality and efficiency.
        When relevant, consider factors like:
        - Network load
        - Signal strength
        - Service quality
        - User patterns
        - Infrastructure capacity
        - Technical requirements
        
        If you need specific data to provide more accurate telecom advice, ask for it."""
    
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
    