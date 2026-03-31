"""
Context management for conversational AI
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
from datetime import datetime
import json

@dataclass
class ConversationContext:
    """Stores conversation context and state"""
    user_id: str
    session_id: str
    messages: List[Dict[str, str]] = field(default_factory=list)
    entities: Dict[str, Any] = field(default_factory=dict)
    intent_history: List[str] = field(default_factory=list)
    current_intent: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

class ContextManager:
    """Manages conversation context across multiple sessions"""
    
    def __init__(self):
        self.contexts: Dict[str, ConversationContext] = {}
    
    def create_context(self, user_id: str, session_id: str) -> ConversationContext:
        """Create a new conversation context"""
        context_key = f"{user_id}_{session_id}"
        context = ConversationContext(user_id=user_id, session_id=session_id)
        self.contexts[context_key] = context
        return context
    
    def get_context(self, user_id: str, session_id: str) -> Optional[ConversationContext]:
        """Retrieve conversation context"""
        context_key = f"{user_id}_{session_id}"
        return self.contexts.get(context_key)
    
    def update_context(self, user_id: str, session_id: str, **updates) -> bool:
        """Update conversation context"""
        context = self.get_context(user_id, session_id)
        if not context:
            return False
        
        for key, value in updates.items():
            if hasattr(context, key):
                setattr(context, key, value)
            elif key == "metadata":
                context.metadata.update(value)
        
        context.updated_at = datetime.now()
        return True
    
    def add_message(self, user_id: str, session_id: str, role: str, content: str) -> bool:
        """Add a message to the conversation history"""
        context = self.get_context(user_id, session_id)
        if not context:
            return False
        
        message = {"role": role, "content": content, "timestamp": datetime.now().isoformat()}
        context.messages.append(message)
        context.updated_at = datetime.now()
        return True
    
    def set_intent(self, user_id: str, session_id: str, intent: str) -> bool:
        """Set the current intent and add to history"""
        context = self.get_context(user_id, session_id)
        if not context:
            return False
        
        context.current_intent = intent
        context.intent_history.append(intent)
        context.updated_at = datetime.now()
        return True
    
    def extract_entities(self, user_id: str, session_id: str, entities: Dict[str, Any]) -> bool:
        """Extract and store entities from conversation"""
        context = self.get_context(user_id, session_id)
        if not context:
            return False
        
        context.entities.update(entities)
        context.updated_at = datetime.now()
        return True
    
    def get_conversation_summary(self, user_id: str, session_id: str) -> Dict[str, Any]:
        """Get a summary of the conversation"""
        context = self.get_context(user_id, session_id)
        if not context:
            return {}
        
        return {
            "user_id": context.user_id,
            "session_id": context.session_id,
            "message_count": len(context.messages),
            "current_intent": context.current_intent,
            "intent_history": context.intent_history,
            "entities": context.entities,
            "duration": (context.updated_at - context.created_at).total_seconds(),
            "last_updated": context.updated_at.isoformat()
        }
    
    def clear_context(self, user_id: str, session_id: str) -> bool:
        """Clear conversation context"""
        context_key = f"{user_id}_{session_id}"
        if context_key in self.contexts:
            del self.contexts[context_key]
            return True
        return False
