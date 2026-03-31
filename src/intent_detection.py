"""
Intent detection and entity extraction
"""

from typing import Dict, List, Any, Optional
import re
from dataclasses import dataclass

@dataclass
class Intent:
    """Represents a detected intent"""
    name: str
    confidence: float
    entities: Dict[str, Any]

class IntentDetector:
    """Simple rule-based intent detector"""
    
    def __init__(self):
        self.intent_patterns = {
            "greeting": [
                r"hello|hi|hey|good morning|good afternoon|good evening",
                r"how are you|how do you do"
            ],
            "goodbye": [
                r"bye|goodbye|see you|farewell|have a good day",
                r"thank you|thanks|appreciate"
            ],
            "complaint": [
                r"problem|issue|complaint|unhappy|dissatisfied|frustrated",
                r"not working|broken|error|mistake|wrong"
            ],
            "inquiry": [
                r"what|how|when|where|why|which|who",
                r"tell me|explain|describe|information"
            ],
            "request": [
                r"please|can you|could you|would you|I need|I want",
                r"help|assist|support|guidance"
            ],
            "technical_support": [
                r"technical|computer|software|hardware|system",
                r"bug|crash|freeze|slow|performance"
            ],
            "escalation": [
                r"manager|supervisor|escalate|urgent|emergency",
                r"speak to someone|talk to human|customer service"
            ]
        }
        
        self.entity_patterns = {
            "severity": [
                (r"urgent|emergency|critical", "high"),
                (r"important|priority", "medium"),
                (r"minor|small|low", "low")
            ],
            "issue_type": [
                (r"login|password|account", "authentication"),
                (r"payment|billing|charge", "billing"),
                (r"delivery|shipping|order", "logistics"),
                (r"feature|functionality", "feature_request")
            ]
        }
    
    async def detect_intent(self, text: str) -> Dict[str, Any]:
        """Detect intent and extract entities from text"""
        text_lower = text.lower()
        
        # Detect intent
        detected_intent = "unknown"
        max_confidence = 0.0
        
        for intent_name, patterns in self.intent_patterns.items():
            confidence = self._calculate_intent_confidence(text_lower, patterns)
            if confidence > max_confidence:
                max_confidence = confidence
                detected_intent = intent_name
        
        # Extract entities
        entities = self._extract_entities(text_lower)
        
        return {
            "intent": detected_intent,
            "confidence": max_confidence,
            "entities": entities
        }
    
    def _calculate_intent_confidence(self, text: str, patterns: List[str]) -> float:
        """Calculate confidence score for intent based on pattern matches"""
        matches = 0
        total_patterns = len(patterns)
        
        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE):
                matches += 1
        
        return matches / total_patterns if total_patterns > 0 else 0.0
    
    def _extract_entities(self, text: str) -> Dict[str, Any]:
        """Extract entities from text using regex patterns"""
        entities = {}
        
        for entity_type, patterns in self.entity_patterns.items():
            for pattern, value in patterns:
                if re.search(pattern, text, re.IGNORECASE):
                    entities[entity_type] = value
                    break
        
        # Extract numbers
        numbers = re.findall(r"\b\d+\b", text)
        if numbers:
            entities["numbers"] = [int(n) for n in numbers]
        
        # Extract email addresses
        emails = re.findall(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b", text)
        if emails:
            entities["emails"] = emails
        
        # Extract phone numbers
        phones = re.findall(r"\b\d{3}[-.]?\d{3}[-.]?\d{4}\b", text)
        if phones:
            entities["phone_numbers"] = phones
        
        return entities
