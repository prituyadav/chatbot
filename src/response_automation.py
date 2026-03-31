"""
Response automation and formatting
"""

from typing import Dict, List, Any, Optional
import re
from datetime import datetime

class ResponseAutomator:
    """Automates response formatting and enhancement"""
    
    def __init__(self):
        self.response_templates = {
            "greeting": [
                "Hello! {greeting}",
                "Hi there! {greeting}",
                "Good {time_of_day}! {greeting}"
            ],
            "complaint": [
                "I understand your frustration. {response}",
                "I apologize for the inconvenience. {response}",
                "I'm sorry to hear about this issue. {response}"
            ],
            "inquiry": [
                "Let me help you with that. {response}",
                "I'd be happy to assist you. {response}",
                "Great question! {response}"
            ],
            "technical_support": [
                "I'll help you resolve this technical issue. {response}",
                "Let's troubleshoot this problem. {response}",
                "I understand the technical difficulty. {response}"
            ],
            "goodbye": [
                "Thank you for contacting us. {response}",
                "Is there anything else I can help you with? {response}",
                "Have a great day! {response}"
            ]
        }
    
    async def format_response(
        self, 
        llm_response: str, 
        intent: str, 
        entities: Dict[str, Any], 
        flow_result: Dict[str, Any]
    ) -> str:
        """Format and enhance the LLM response"""
        # Clean up the response
        cleaned_response = self._clean_response(llm_response)
        
        # Apply intent-specific formatting
        formatted_response = self._apply_intent_formatting(cleaned_response, intent)
        
        # Add contextual enhancements
        enhanced_response = self._add_contextual_enhancements(
            formatted_response, 
            intent, 
            entities, 
            flow_result
        )
        
        # Final formatting
        final_response = self._final_formatting(enhanced_response)
        
        return final_response
    
    def _clean_response(self, response: str) -> str:
        """Clean up the LLM response"""
        # Remove extra whitespace
        response = re.sub(r"\s+", " ", response).strip()
        
        # Remove common LLM artifacts
        response = re.sub(r"\[.*?\]", "", response)
        response = re.sub(r"\(.*?\)", "", response)
        
        # Ensure proper capitalization
        if response and len(response) > 0:
            response = response[0].upper() + response[1:]
        
        # Ensure proper ending punctuation
        if response and response[-1] not in [".", "!", "?"]:
            response += "."
        
        return response
    
    def _apply_intent_formatting(self, response: str, intent: str) -> str:
        """Apply intent-specific formatting"""
        templates = self.response_templates.get(intent, [])
        
        if templates:
            # Select a template (could be random or based on context)
            template = templates[0]  # Simple selection
            
            # Get time of day for greetings
            time_of_day = self._get_time_of_day()
            
            formatted = template.format(
                response=response,
                time_of_day=time_of_day,
                greeting=response
            )
            
            return formatted
        
        return response
    
    def _add_contextual_enhancements(
        self, 
        response: str, 
        intent: str, 
        entities: Dict[str, Any], 
        flow_result: Dict[str, Any]
    ) -> str:
        """Add contextual enhancements based on entities and flow state"""
        enhanced = response
        
        # Add severity indicators
        if entities.get("severity") == "high":
            enhanced = f"⚠️ {enhanced}"
        
        # Add follow-up suggestions for certain intents
        if intent in ["inquiry", "request"]:
            enhanced += "\n\nIs there anything specific about this you'd like me to elaborate on?"
        
        # Add next step hints based on flow state
        flow_state = flow_result.get("state")
        if flow_state == "information_gathering":
            enhanced += "\n\nPlease provide more details so I can better assist you."
        elif flow_state == "follow_up":
            enhanced += "\n\nHow satisfied are you with this response?"
        
        return enhanced
    
    def _final_formatting(self, response: str) -> str:
        """Apply final formatting touches"""
        # Split into paragraphs if too long
        if len(response) > 200:
            sentences = response.split(". ")
            if len(sentences) > 3:
                # Insert paragraph breaks
                mid_point = len(sentences) // 2
                sentences.insert(mid_point, "\n\n")
                response = ". ".join(sentences)
        
        return response
    
    def _get_time_of_day(self) -> str:
        """Get current time of day"""
        hour = datetime.now().hour
        
        if 5 <= hour < 12:
            return "morning"
        elif 12 <= hour < 17:
            return "afternoon"
        elif 17 <= hour < 21:
            return "evening"
        else:
            return "night"
    
    def add_emotional_tone(self, response: str, tone: str) -> str:
        """Add emotional tone to response"""
        tone_modifiers = {
            "empathetic": ["I understand", "I can see", "I appreciate"],
            "enthusiastic": ["Great!", "Excellent!", "Wonderful!"],
            "professional": ["Certainly", "Absolutely", "Definitely"],
            "casual": ["Sure", "No problem", "Absolutely"]
        }
        
        modifiers = tone_modifiers.get(tone, [])
        if modifiers:
            modifier = modifiers[0]  # Simple selection
            return f"{modifier} {response}"
        
        return response
    
    def format_list_response(self, items: List[str], title: str = "Here are the options:") -> str:
        """Format a list of items as a response"""
        if not items:
            return "No items available."
        
        response = f"{title}\n\n"
        for i, item in enumerate(items, 1):
            response += f"{i}. {item}\n"
        
        return response.strip()
    
    def format_error_response(self, error: str, suggestion: str = None) -> str:
        """Format an error response with helpful suggestions"""
        response = f"I apologize, but {error}."
        
        if suggestion:
            response += f" {suggestion}"
        
        response += "\n\nPlease try again or contact support if the issue persists."
        
        return response
