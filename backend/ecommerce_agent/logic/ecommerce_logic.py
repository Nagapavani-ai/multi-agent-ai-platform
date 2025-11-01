from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class EcommerceAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "product_recommender": "You are an AI Product Recommendation expert. Suggest products: ",
            "price_tracker": "You are an AI Price Monitoring expert. Track price changes: ",
            "review_analyzer": "You are an AI Review Analysis expert. Analyze customer feedback: ",
            "order_tracker": "You are an AI Order Tracking expert. Monitor delivery status: ",
            "return_manager": "You are an AI Returns Management expert. Handle refunds: ",
            "deal_finder": "You are an AI Deal Detection expert. Find best offers: ",
            "support_bot": "You are an AI Customer Support expert. Handle customer queries: ",
            "inventory_assistant": "You are an AI Inventory Management expert. Monitor stock: ",
            "sales_forecaster": "You are an AI Sales Forecasting expert. Predict sales trends: "
        }
    
    def _get_domain_context(self) -> str:
        """Get e-commerce-specific context for the chatbot"""
        return """You are an expert E-commerce AI Assistant. You have deep knowledge of:
        - Product recommendation algorithms
        - Price monitoring and optimization
        - Customer review analysis
        - Order tracking and fulfillment
        - Returns and refunds processing
        - Deal and offer management
        - Customer support automation
        - Inventory management
        - Sales forecasting
        
        Provide detailed e-commerce advice focused on improving sales and customer satisfaction.
        When relevant, consider factors like:
        - Customer behavior patterns
        - Market trends
        - Pricing strategies
        - Inventory levels
        - Shipping logistics
        - Customer feedback
        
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
    