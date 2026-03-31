"""
OpenAI LLM Provider implementation
"""

import openai
from typing import Dict, List, Optional
from .base_provider import BaseLLMProvider

class OpenAIProvider(BaseLLMProvider):
    """OpenAI LLM provider implementation"""
    
    def __init__(self, api_key: str, model: str = "gpt-3.5-turbo", **kwargs):
        super().__init__(api_key, model, **kwargs)
        self.client = openai.AsyncOpenAI(api_key=api_key)
    
    async def generate_response(
        self, 
        messages: List[Dict[str, str]], 
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None
    ) -> str:
        """Generate a response using OpenAI's API"""
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=max_tokens or self.config.get("max_tokens", 1000),
                temperature=temperature or self.config.get("temperature", 0.7)
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"OpenAI API error: {str(e)}")
    
    async def get_embeddings(self, text: str) -> List[float]:
        """Get text embeddings using OpenAI's embedding model"""
        try:
            response = await self.client.embeddings.create(
                model="text-embedding-ada-002",
                input=text
            )
            return response.data[0].embedding
        except Exception as e:
            raise Exception(f"OpenAI embedding error: {str(e)}")
    
    def validate_api_key(self) -> bool:
        """Validate the OpenAI API key"""
        try:
            # Simple validation by checking key format
            return bool(self.api_key and self.api_key.startswith("sk-"))
        except:
            return False
