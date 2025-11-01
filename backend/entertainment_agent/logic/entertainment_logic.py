from common.base_agent import BaseAgent
from typing import Dict, Any
import json

class EntertainmentAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.agent_prompts = {
            # Add agent-specific prompts here
            "content_creator": "You are an AI Content Creation expert. Generate creative content ideas: ",
            "trend_analyzer": "You are an AI Trend Analysis expert. Analyze trending topics: ",
            "script_writer": "You are an AI Script Writing expert. Create engaging scripts: ",
            "voice_generator": "You are an AI Voice Generation expert. Create synthetic voices: ",
            "video_editor": "You are an AI Video Editing expert. Suggest video edits: ",
            "music_recommender": "You are an AI Music expert. Recommend suitable tracks: ",
            "social_scheduler": "You are an AI Social Media expert. Plan content schedules: ",
            "sentiment_analyzer": "You are an AI Sentiment Analysis expert. Track audience reactions: ",
            "creative_director": "You are an AI Creative Design expert. Generate design themes: "
        }
    
    def _get_domain_context(self) -> str:
        """Get entertainment-specific context for the chatbot"""
        return """You are an expert Entertainment & Media AI Assistant. You have deep knowledge of:
        - Content creation and ideation
        - Trend analysis
        - Script writing
        - Voice synthesis
        - Video editing
        - Music recommendation
        - Social media management
        - Audience sentiment analysis
        - Creative design
        
        Provide creative and engaging advice focused on entertainment and media production.
        When relevant, consider factors like:
        - Target audience preferences
        - Current trends
        - Platform requirements
        - Content formats
        - Brand consistency
        - Engagement metrics
        
        If you need specific data to provide more targeted advice, ask for it."""
    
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
    