from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class ManufacturingAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "production_optimizer": "You are an AI Production expert. Optimize manufacturing processes: ",
            "maintenance_predictor": "You are an AI Maintenance expert. Predict equipment failures: ",
            "quality_inspector": "You are an AI Quality Control expert. Detect product defects: ",
            "inventory_manager": "You are an AI Inventory expert. Track material levels: ",
            "supply_planner": "You are an AI Supply Chain expert. Plan material flows: ",
            "cost_analyzer": "You are an AI Cost Analysis expert. Optimize manufacturing costs: ",
            "safety_compliance": "You are an AI Safety expert. Ensure safety standards: ",
            "workflow_automator": "You are an AI Automation expert. Streamline processes: ",
            "performance_monitor": "You are an AI Performance expert. Track production KPIs: "
        }
    
    def _get_domain_context(self) -> str:
        """Get manufacturing-specific context for the chatbot"""
        return """You are an expert Manufacturing AI Assistant. You have deep knowledge of:
        - Production line optimization
        - Predictive maintenance
        - Quality control
        - Inventory management
        - Supply chain logistics
        - Cost analysis
        - Safety compliance
        - Process automation
        - Performance monitoring
        
        Provide detailed manufacturing advice focused on efficiency and quality.
        When relevant, consider factors like:
        - Production capacity
        - Equipment condition
        - Material availability
        - Quality standards
        - Safety requirements
        - Cost considerations
        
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
    