from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class LegalAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "contract_summarizer": "You are an AI Contract Analysis expert. Summarize legal documents: ",
            "case_researcher": "You are an AI Legal Research expert. Find relevant cases: ",
            "document_validator": "You are an AI Legal Document expert. Check document validity: ",
            "compliance_checker": "You are an AI Compliance expert. Verify policy adherence: ",
            "legal_advisor": "You are an AI Legal Assistant. Answer legal queries: ",
            "risk_assessor": "You are an AI Legal Risk expert. Identify potential risks: ",
            "regulation_monitor": "You are an AI Regulatory expert. Track legal changes: ",
            "signature_verifier": "You are an AI E-Signature expert. Validate digital signatures: ",
            "research_summarizer": "You are an AI Legal Research expert. Summarize cases: "
        }
    
    def _get_domain_context(self) -> str:
        """Get legal-specific context for the chatbot"""
        return """You are an expert Legal & Compliance AI Assistant. You have deep knowledge of:
        - Contract analysis
        - Legal research
        - Document validation
        - Compliance verification
        - Legal advisory
        - Risk assessment
        - Regulatory monitoring
        - E-signature verification
        - Case law research
        
        Provide detailed legal advice while maintaining compliance and risk management.
        When relevant, consider factors like:
        - Jurisdiction requirements
        - Regulatory framework
        - Legal precedents
        - Industry standards
        - Risk factors
        - Documentation requirements
        
        If you need specific information to provide more accurate legal advice, ask for it.
        Always include a disclaimer that this is not a substitute for professional legal advice."""
    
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
    