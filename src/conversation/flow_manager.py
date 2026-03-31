"""
Conversation flow management for domain-specific interactions
"""

from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass
from enum import Enum
import asyncio

class FlowState(Enum):
    """Conversation flow states"""
    GREETING = "greeting"
    INFORMATION_GATHERING = "information_gathering"
    PROCESSING = "processing"
    RESPONSE_GENERATION = "response_generation"
    FOLLOW_UP = "follow_up"
    ENDING = "ending"

@dataclass
class FlowStep:
    """Represents a step in the conversation flow"""
    name: str
    state: FlowState
    handler: Callable
    next_steps: List[str]
    conditions: Optional[Dict[str, Any]] = None

class ConversationFlowManager:
    """Manages conversation flows for different domains"""
    
    def __init__(self):
        self.flows: Dict[str, Dict[str, FlowStep]] = {}
        self.current_flows: Dict[str, str] = {}  # user_session -> flow_name
        self.current_steps: Dict[str, str] = {}  # user_session -> step_name
    
    def register_flow(self, flow_name: str, steps: Dict[str, FlowStep]):
        """Register a new conversation flow"""
        self.flows[flow_name] = steps
    
    def start_flow(self, user_session: str, flow_name: str) -> bool:
        """Start a conversation flow for a user session"""
        if flow_name not in self.flows:
            return False
        
        self.current_flows[user_session] = flow_name
        # Start with the first step
        first_step = next(iter(self.flows[flow_name].keys()))
        self.current_steps[user_session] = first_step
        return True
    
    def get_current_step(self, user_session: str) -> Optional[FlowStep]:
        """Get the current step for a user session"""
        if user_session not in self.current_flows:
            return None
        
        flow_name = self.current_flows[user_session]
        step_name = self.current_steps.get(user_session)
        
        if flow_name in self.flows and step_name in self.flows[flow_name]:
            return self.flows[flow_name][step_name]
        
        return None
    
    async def execute_step(self, user_session: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the current step in the conversation flow"""
        current_step = self.get_current_step(user_session)
        if not current_step:
            return {"error": "No active flow step"}
        
        try:
            # Execute the step handler
            result = await current_step.handler(context)
            
            # Determine next step based on conditions
            next_step = self._determine_next_step(user_session, result)
            if next_step:
                self.current_steps[user_session] = next_step
            
            return {
                "step": current_step.name,
                "state": current_step.state.value,
                "result": result,
                "next_step": next_step
            }
        
        except Exception as e:
            return {"error": f"Step execution failed: {str(e)}"}
    
    def _determine_next_step(self, user_session: str, result: Dict[str, Any]) -> Optional[str]:
        """Determine the next step based on conditions and results"""
        current_step = self.get_current_step(user_session)
        if not current_step:
            return None
        
        # Check if there are conditions to evaluate
        if current_step.conditions:
            for condition, next_step in current_step.conditions.items():
                if self._evaluate_condition(condition, result):
                    return next_step
        
        # Default to first next step
        if current_step.next_steps:
            return current_step.next_steps[0]
        
        return None
    
    def _evaluate_condition(self, condition: str, result: Dict[str, Any]) -> bool:
        """Evaluate a condition against the result"""
        # Simple condition evaluation - can be extended
        if condition.startswith("intent:"):
            expected_intent = condition.split(":", 1)[1]
            return result.get("intent") == expected_intent
        elif condition.startswith("entity:"):
            entity_condition = condition.split(":", 1)[1]
            entity_name, expected_value = entity_condition.split("=", 1)
            return result.get("entities", {}).get(entity_name) == expected_value
        elif condition.startswith("complete:"):
            return result.get("complete", False)
        
        return False
    
    def end_flow(self, user_session: str) -> bool:
        """End the current conversation flow"""
        if user_session in self.current_flows:
            del self.current_flows[user_session]
        if user_session in self.current_steps:
            del self.current_steps[user_session]
        return True
    
    def get_flow_status(self, user_session: str) -> Dict[str, Any]:
        """Get the status of the current flow"""
        if user_session not in self.current_flows:
            return {"status": "no_active_flow"}
        
        flow_name = self.current_flows[user_session]
        step_name = self.current_steps.get(user_session, "unknown")
        current_step = self.get_current_step(user_session)
        
        return {
            "status": "active",
            "flow_name": flow_name,
            "current_step": step_name,
            "step_state": current_step.state.value if current_step else None,
            "available_next_steps": current_step.next_steps if current_step else []
        }
