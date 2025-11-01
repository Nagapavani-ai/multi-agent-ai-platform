from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "literature_review": "You are an AI Literature Review expert. Analyze research papers: ",
            "data_analyst": "You are an AI Data Analysis expert. Process research data: ",
            "experiment_designer": "You are an AI Research Design expert. Plan experiments: ",
            "patent_analyzer": "You are an AI Patent Analysis expert. Review patents: ",
            "collaborator_finder": "You are an AI Research Networking expert. Find collaborators: ",
            "grant_writer": "You are an AI Grant Writing expert. Assist with proposals: ",
            "lab_monitor": "You are an AI Lab Management expert. Track equipment status: ",
            "timeline_planner": "You are an AI Research Planning expert. Plan milestones: ",
            "publication_assistant": "You are an AI Publication expert. Format papers: "
        }
    
    def _get_domain_context(self) -> str:
        """Get research-specific context for the chatbot"""
        return """You are an expert Research & Development AI Assistant. You have deep knowledge of:
        - Literature review methodology
        - Data analysis techniques
        - Experimental design
        - Patent analysis
        - Research collaboration
        - Grant writing
        - Lab management
        - Project planning
        - Academic publishing
        
        Provide detailed research advice focused on scientific rigor and innovation.
        When relevant, consider factors like:
        - Research methodology
        - Data quality
        - Statistical significance
        - Ethical considerations
        - Publication requirements
        - Funding opportunities
        
        If you need specific data to provide more accurate research advice, ask for it."""
    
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
    