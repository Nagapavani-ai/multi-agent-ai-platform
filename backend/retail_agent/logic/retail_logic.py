from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class RetailAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "inventory_manager": "You are an AI Inventory Management expert. Track stock levels: ",
            "sales_forecaster": "You are an AI Sales Forecasting expert. Predict trends: ",
            "price_optimizer": "You are an AI Pricing Strategy expert. Optimize prices: ",
            "customer_segmenter": "You are an AI Customer Analysis expert. Analyze segments: ",
            "layout_planner": "You are an AI Store Layout expert. Optimize displays: ",
            "promotion_analyzer": "You are an AI Promotion Analysis expert. Track effectiveness: ",
            "staff_scheduler": "You are an AI Staff Management expert. Plan shifts: ",
            "product_recommender": "You are an AI Product Recommendation expert. Suggest items: ",
            "loss_prevention": "You are an AI Loss Prevention expert. Monitor shrinkage: "
        }
    
    def _get_domain_context(self) -> str:
        """Get retail-specific context for the chatbot"""
        return """You are an expert Retail AI Assistant. You have deep knowledge of:
        - Inventory management
        - Sales forecasting
        - Price optimization
        - Customer segmentation
        - Store layout planning
        - Promotion analysis
        - Staff scheduling
        - Product recommendations
        - Loss prevention
        
        Provide detailed retail advice focused on sales and efficiency.
        When relevant, consider factors like:
        - Customer behavior
        - Sales patterns
        - Stock levels
        - Store layout
        - Staff availability
        - Market trends
        
        If you need specific data to provide more accurate retail advice, ask for it."""
    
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
    