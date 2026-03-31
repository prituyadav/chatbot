"""
Anthropic Claude LLM Provider implementation
"""

import anthropic
from typing import Dict, List, Optional
from .base_provider import BaseLLMProvider

class AnthropicProvider(BaseLLMProvider):
    """Anthropic Claude LLM provider implementation"""
    
    def __init__(self, api_key: str, model: str = "claude-3-sonnet-20240229", **kwargs):
        super().__init__(api_key, model, **kwargs)
        self.client = anthropic.AsyncAnthropic(api_key=api_key)
    
    async def generate_response(
        self, 
        messages: List[Dict[str, str]], 
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None
    ) -> str:
        """Generate a response using Anthropic's Claude API"""
        try:
            # Convert OpenAI format messages to Claude format
            claude_messages = self._convert_messages_format(messages)
            
            response = await self.client.messages.create(
                model=self.model,
                messages=claude_messages,
                max_tokens=max_tokens or self.config.get("max_tokens", 1000),
                temperature=temperature or self.config.get("temperature", 0.7)
            )
            return response.content[0].text
        except Exception as e:
            raise Exception(f"Anthropic API error: {str(e)}")
    
    async def get_embeddings(self, text: str) -> List[float]:
        """Get text embeddings (placeholder - Anthropic doesn't provide embeddings API)"""
        # Note: Anthropic doesn't provide embeddings API
        # This would need to use a different provider for embeddings
        raise NotImplementedError("Anthropic doesn't provide embeddings API")
    
    def validate_api_key(self) -> bool:
        """Validate the Anthropic API key"""
        try:
            # Simple validation by checking key format
            return bool(self.api_key and len(self.api_key) > 20)
        except:
            return False
    
    def _convert_messages_format(self, messages: List[Dict[str, str]]) -> List[Dict[str, str]]:
        """Convert OpenAI message format to Claude format"""
        claude_messages = []
        
        for message in messages:
            role = message.get("role", "user")
            content = message.get("content", "")
            
            # Claude expects "user" and "assistant" roles
            if role == "system":
                # Add system message as first user message
                claude_messages.append({"role": "user", "content": f"System: {content}"})
            elif role in ["user", "assistant"]:
                claude_messages.append({"role": role, "content": content})
        
        return claude_messages
