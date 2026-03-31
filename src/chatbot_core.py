"""
Core chatbot implementation integrating all components
"""

from typing import Dict, List, Any, Optional
import asyncio
import logging

from .config import Config
from .llm_providers import OpenAIProvider, AnthropicProvider
from .conversation import ConversationFlowManager, ContextManager, DomainFlowHandler
from .intent_detection import IntentDetector
from .response_automation import ResponseAutomator

class ChatbotCore:
    """Main chatbot core integrating all components"""
    
    def __init__(self, config: Config):
        self.config = config
        self.logger = logging.getLogger(__name__)
        
        # Initialize LLM providers
        self.openai_provider = OpenAIProvider(
            api_key=config.OPENAI_API_KEY,
            model=config.OPENAI_MODEL,
            max_tokens=config.MAX_TOKENS,
            temperature=config.TEMPERATURE
        )
        
        self.anthropic_provider = AnthropicProvider(
            api_key=config.ANTHROPIC_API_KEY,
            model=config.ANTHROPIC_MODEL,
            max_tokens=config.MAX_TOKENS,
            temperature=config.TEMPERATURE
        )
        
        # Initialize conversation components
        self.context_manager = ContextManager()
        self.flow_manager = ConversationFlowManager()
        self.domain_handler = DomainFlowHandler()
        self.intent_detector = IntentDetector()
        self.response_automator = ResponseAutomator()
        
        # Register domain flows
        for domain_name, flow_steps in self.domain_handler.domain_templates.items():
            self.flow_manager.register_flow(domain_name, flow_steps)
        
        # Set default provider
        self.current_provider = self.openai_provider
    
    def set_provider(self, provider_name: str) -> bool:
        """Switch between LLM providers"""
        if provider_name == "openai":
            self.current_provider = self.openai_provider
            return True
        elif provider_name == "anthropic":
            self.current_provider = self.anthropic_provider
            return True
        return False
    
    async def process_message(
        self, 
        user_id: str, 
        session_id: str, 
        message: str,
        domain: str = "general_assistant"
    ) -> Dict[str, Any]:
        """Process a user message and generate response"""
        try:
            # Get or create conversation context
            context = self.context_manager.get_context(user_id, session_id)
            if not context:
                context = self.context_manager.create_context(user_id, session_id)
                # Start conversation flow
                self.flow_manager.start_flow(f"{user_id}_{session_id}", domain)
            
            # Add user message to context
            self.context_manager.add_message(user_id, session_id, "user", message)
            
            # Detect intent
            intent_result = await self.intent_detector.detect_intent(message)
            intent = intent_result.get("intent", "unknown")
            entities = intent_result.get("entities", {})
            
            # Update context with intent and entities
            self.context_manager.set_intent(user_id, session_id, intent)
            self.context_manager.extract_entities(user_id, session_id, entities)
            
            # Execute conversation flow step
            flow_context = {
                "user_message": message,
                "intent": intent,
                "entities": entities,
                "context": context
            }
            
            flow_result = await self.flow_manager.execute_step(f"{user_id}_{session_id}", flow_context)
            
            # Generate response using LLM
            messages = self._build_messages(context, message, flow_result)
            llm_response = await self.current_provider.generate_response(messages)
            
            # Automate response formatting
            final_response = await self.response_automator.format_response(
                llm_response, 
                intent, 
                entities, 
                flow_result
            )
            
            # Add assistant response to context
            self.context_manager.add_message(user_id, session_id, "assistant", final_response)
            
            return {
                "response": final_response,
                "intent": intent,
                "entities": entities,
                "flow_state": flow_result,
                "provider": type(self.current_provider).__name__
            }
            
        except Exception as e:
            self.logger.error(f"Error processing message: {str(e)}")
            return {
                "response": "I apologize, but I encountered an error processing your request.",
                "error": str(e)
            }
    
    def _build_messages(
        self, 
        context: Any, 
        current_message: str, 
        flow_result: Dict[str, Any]
    ) -> List[Dict[str, str]]:
        """Build message list for LLM API"""
        messages = []
        
        # Add system prompt based on flow state
        system_prompt = self._get_system_prompt(flow_result.get("state"))
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        
        # Add conversation history (last 10 messages)
        recent_messages = context.messages[-10:] if len(context.messages) > 10 else context.messages
        for msg in recent_messages:
            messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })
        
        # Add current message if not already in history
        if not context.messages or context.messages[-1].get("content") != current_message:
            messages.append({"role": "user", "content": current_message})
        
        return messages
    
    def _get_system_prompt(self, flow_state: Optional[str]) -> str:
        """Get appropriate system prompt based on flow state"""
        prompts = {
            "greeting": "You are a helpful AI assistant. Greet the user warmly and professionally.",
            "information_gathering": "You are gathering information from the user. Ask clarifying questions to understand their needs.",
            "processing": "You are processing the user's request. Acknowledge their input and explain what you're doing.",
            "response_generation": "You are generating a helpful response based on the user's needs.",
            "follow_up": "You are checking if the user needs additional help. Be proactive and offer further assistance.",
            "ending": "You are ending the conversation. Thank the user and provide a positive closing."
        }
        
        return prompts.get(flow_state, "You are a helpful AI assistant. Provide accurate and helpful responses.")
    
    def get_conversation_summary(self, user_id: str, session_id: str) -> Dict[str, Any]:
        """Get conversation summary"""
        return self.context_manager.get_conversation_summary(user_id, session_id)
    
    def clear_conversation(self, user_id: str, session_id: str) -> bool:
        """Clear conversation history"""
        self.flow_manager.end_flow(f"{user_id}_{session_id}")
        return self.context_manager.clear_context(user_id, session_id)
