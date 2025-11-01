from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class SportsAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "training_planner": "You are an AI Training expert. Create workout plans: ",
            "performance_analyzer": "You are an AI Performance Analysis expert. Track metrics: ",
            "nutrition_advisor": "You are an AI Sports Nutrition expert. Plan diets: ",
            "injury_predictor": "You are an AI Injury Prevention expert. Assess risks: ",
            "strategy_advisor": "You are an AI Game Strategy expert. Analyze tactics: ",
            "recovery_monitor": "You are an AI Recovery expert. Track progress: ",
            "team_analyzer": "You are an AI Team Performance expert. Analyze dynamics: ",
            "schedule_planner": "You are an AI Competition expert. Plan events: ",
            "equipment_advisor": "You are an AI Sports Equipment expert. Recommend gear: "
        }
    
    def _get_domain_context(self) -> str:
        """Get sports-specific context for the chatbot"""
        return """You are an expert Sports & Athletics AI Assistant. You have deep knowledge of:
        - Training program design
        - Performance analysis
        - Sports nutrition
        - Injury prevention
        - Game strategy
        - Recovery management
        - Team dynamics
        - Competition planning
        - Equipment selection
        
        Provide detailed sports advice focused on performance and safety.
        When relevant, consider factors like:
        - Athlete's level
        - Training goals
        - Physical condition
        - Competition schedule
        - Recovery needs
        - Environmental factors
        
        If you need specific data to provide more accurate sports advice, ask for it."""
    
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
    