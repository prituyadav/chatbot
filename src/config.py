"""
Configuration management for AI Chatbot Exploration
"""

import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration class for the chatbot system"""
    
    # OpenAI Configuration
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
    
    # Anthropic Configuration
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
    ANTHROPIC_MODEL: str = os.getenv("ANTHROPIC_MODEL", "claude-3-sonnet-20240229")
    
    # General Configuration
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    MAX_TOKENS: int = int(os.getenv("MAX_TOKENS", "1000"))
    TEMPERATURE: float = float(os.getenv("TEMPERATURE", "0.7"))
    
    # Voice Configuration
    SPEECH_RECOGNITION_ENGINE: str = os.getenv("SPEECH_RECOGNITION_ENGINE", "google")
    TTS_ENGINE: str = os.getenv("TTS_ENGINE", "sapi5")
    VOICE_RATE: int = int(os.getenv("VOICE_RATE", "200"))
    
    @classmethod
    def validate(cls) -> bool:
        """Validate that required configuration is present"""
        required_keys = [
            "OPENAI_API_KEY",
            "ANTHROPIC_API_KEY"
        ]
        
        for key in required_keys:
            if not getattr(cls, key):
                print(f"Warning: {key} is not configured")
                return False
        
        return True
