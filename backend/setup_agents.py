import os
import shutil
import json

# Base paths
BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.join(BACKEND_DIR, 'agriculture_agent')

def create_agent_structure(agent_name, port):
    """Create a new agent structure based on the agriculture template"""
    agent_dir = os.path.join(BACKEND_DIR, f'{agent_name}_agent')
    
    # Create main directory if it doesn't exist
    if not os.path.exists(agent_dir):
        os.makedirs(agent_dir)
        
    # Create logic directory
    logic_dir = os.path.join(agent_dir, 'logic')
    if not os.path.exists(logic_dir):
        os.makedirs(logic_dir)
        
    # Copy and modify app.py
    with open(os.path.join(TEMPLATE_DIR, 'app.py'), 'r') as f:
        content = f.read()
    content = content.replace('agriculture', agent_name)
    content = content.replace('5001', str(port))
    with open(os.path.join(agent_dir, 'app.py'), 'w') as f:
        f.write(content)
        
    # Copy and modify requirements.txt
    shutil.copy(
        os.path.join(TEMPLATE_DIR, 'requirements.txt'),
        os.path.join(agent_dir, 'requirements.txt')
    )
    
    # Create agent logic file
    logic_template = f'''from ...common.base_agent import BaseAgent
from typing import Dict, Any
import json

class {agent_name.title()}Agent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {{
            # Add agent-specific prompts here
        }}
        
    def _get_domain_context(self) -> str:
        """Get domain-specific context for the chatbot"""
        contexts = {{
            "telecommunications": """You are an expert Telecommunications AI Assistant. You have deep knowledge of:
                - Network infrastructure and management
                - Bandwidth optimization and allocation
                - Signal processing and transmission
                - Service quality monitoring
                - Customer support and technical troubleshooting
                - Usage pattern analysis
                - Infrastructure planning
                - Coverage optimization
                Provide detailed technical advice while making it accessible to users.""",
                
            "research": """You are an expert Research & Development AI Assistant. You have deep knowledge of:
                - Scientific research methodologies
                - Data analysis and interpretation
                - Experimental design
                - Patent analysis and innovation
                - Research collaboration
                - Grant writing and funding
                - Laboratory management
                - Publication processes
                Provide scientifically accurate and methodologically sound advice.""",
                
            "sports": """You are an expert Sports & Athletics AI Assistant. You have deep knowledge of:
                - Training and conditioning
                - Performance analysis
                - Sports nutrition
                - Injury prevention and recovery
                - Game strategy and tactics
                - Team dynamics
                - Competition planning
                - Athletic equipment
                Provide advice based on sports science and professional practices.""",
                
            "retail": """You are an expert Retail AI Assistant. You have deep knowledge of:
                - Inventory management
                - Sales forecasting
                - Price optimization
                - Customer behavior analysis
                - Store operations
                - Merchandising
                - Staff management
                - Loss prevention
                Provide practical advice focused on retail operations and customer service.""",
                
            "hospitality": """You are an expert Hospitality AI Assistant. You have deep knowledge of:
                - Guest experience management
                - Hotel operations
                - Revenue management
                - Service quality
                - Event planning
                - Inventory control
                - Staff scheduling
                - Facility maintenance
                Provide advice focused on hospitality excellence and guest satisfaction."""
        }}
        return contexts.get("{agent_name}", "You are an AI assistant specializing in {agent_name}.")
    
    def process_request(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        try:
            query = request_data.get('query', '')
            agent_type = request_data.get('agent_type', '')
            
            if not query or not agent_type:
                return self._format_response("Missing query or agent type", success=False)
            
            if agent_type not in self.agent_prompts:
                return self._format_response(f"Unknown agent type: {{agent_type}}", success=False)
            
            # Prepare the prompt for OpenAI
            prompt = self.agent_prompts[agent_type]
            messages = [
                {{"role": "system", "content": prompt}},
                {{"role": "user", "content": query}}
            ]
            
            # Get response from OpenAI
            response = self._call_openai(messages)
            
            return self._format_response(response)
            
        except Exception as e:
            return self.handle_error(e)
    '''
    
    with open(os.path.join(logic_dir, f'{agent_name}_logic.py'), 'w') as f:
        f.write(logic_template)

def main():
    """Create all agent structures"""
    agents = [
        ('telecommunications', 5004),
        ('research', 5005),
        ('sports', 5006),
        ('retail', 5007),
        ('hospitality', 5008),
        ('realestate', 5009),
        ('ecommerce', 5010),
        ('cybersecurity', 5011),
        ('manufacturing', 5012),
        ('legal', 5013),
        ('energy', 5014),
        ('entertainment', 5015),
        ('transportation', 5016)
    ]
    
    for agent_name, port in agents:
        print(f"Creating {agent_name} agent structure...")
        create_agent_structure(agent_name, port)
        print(f"Created {agent_name} agent structure successfully!")

if __name__ == '__main__':
    main()