from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class CybersecurityAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "threat_detector": "You are an AI Threat Detection expert. Identify potential security breaches: ",
            "phishing_analyzer": "You are an AI Phishing Detection expert. Analyze suspicious content: ",
            "password_checker": "You are an AI Password Security expert. Rate password strength: ",
            "malware_scanner": "You are an AI Malware Detection expert. Scan for malicious files: ",
            "network_monitor": "You are an AI Network Security expert. Monitor network traffic: ",
            "vulnerability_reporter": "You are an AI Vulnerability Assessment expert. Find system weaknesses: ",
            "incident_responder": "You are an AI Incident Response expert. Provide action plans: ",
            "encryption_advisor": "You are an AI Encryption expert. Recommend security methods: ",
            "security_trainer": "You are an AI Security Awareness expert. Educate on cybersecurity: "
        }
    
    def _get_domain_context(self) -> str:
        """Get cybersecurity-specific context for the chatbot"""
        return """You are an expert Cybersecurity AI Assistant. You have deep knowledge of:
        - Threat detection and prevention
        - Phishing and social engineering
        - Password security
        - Malware analysis
        - Network security
        - Vulnerability assessment
        - Incident response
        - Encryption methods
        - Security awareness training
        
        Provide detailed technical advice while maintaining security best practices.
        When relevant, consider factors like:
        - Current threat landscape
        - Security compliance requirements
        - Risk assessment
        - System vulnerabilities
        - User behavior
        - Industry standards
        
        If you need specific data to provide more accurate security advice, ask for it."""
    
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
    