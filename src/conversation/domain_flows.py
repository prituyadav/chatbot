"""
Domain-specific conversation flows
"""

from typing import Dict, List, Any, Optional
from .flow_manager import FlowStep, FlowState
import asyncio

class DomainFlowHandler:
    """Handles domain-specific conversation flows"""
    
    def __init__(self):
        self.domain_templates = {
            "customer_service": self._create_customer_service_flow(),
            "technical_support": self._create_technical_support_flow(),
            "general_assistant": self._create_general_assistant_flow()
        }
    
    def get_domain_flow(self, domain: str) -> Dict[str, FlowStep]:
        """Get conversation flow for a specific domain"""
        return self.domain_templates.get(domain, self.domain_templates["general_assistant"])
    
    def _create_customer_service_flow(self) -> Dict[str, FlowStep]:
        """Create customer service conversation flow"""
        steps = {
            "greeting": FlowStep(
                name="greeting",
                state=FlowState.GREETING,
                handler=self._handle_greeting,
                next_steps=["identify_issue"],
                conditions={"intent:greeting": "identify_issue"}
            ),
            "identify_issue": FlowStep(
                name="identify_issue",
                state=FlowState.INFORMATION_GATHERING,
                handler=self._handle_issue_identification,
                next_steps=["gather_details", "provide_solution"],
                conditions={"intent:complaint": "gather_details", "intent:inquiry": "provide_solution"}
            ),
            "gather_details": FlowStep(
                name="gather_details",
                state=FlowState.INFORMATION_GATHERING,
                handler=self._handle_detail_gathering,
                next_steps=["provide_solution"],
                conditions={"complete:true": "provide_solution"}
            ),
            "provide_solution": FlowStep(
                name="provide_solution",
                state=FlowState.RESPONSE_GENERATION,
                handler=self._handle_solution_provision,
                next_steps=["follow_up"],
                conditions={"complete:true": "follow_up"}
            ),
            "follow_up": FlowStep(
                name="follow_up",
                state=FlowState.FOLLOW_UP,
                handler=self._handle_follow_up,
                next_steps=["ending", "identify_issue"],
                conditions={"intent:more_help": "identify_issue", "complete:true": "ending"}
            ),
            "ending": FlowStep(
                name="ending",
                state=FlowState.ENDING,
                handler=self._handle_ending,
                next_steps=[]
            )
        }
        return steps
    
    def _create_technical_support_flow(self) -> Dict[str, FlowStep]:
        """Create technical support conversation flow"""
        steps = {
            "greeting": FlowStep(
                name="greeting",
                state=FlowState.GREETING,
                handler=self._handle_greeting,
                next_steps=["diagnose_issue"]
            ),
            "diagnose_issue": FlowStep(
                name="diagnose_issue",
                state=FlowState.INFORMATION_GATHERING,
                handler=self._handle_technical_diagnosis,
                next_steps=["provide_solution", "escalate"],
                conditions={"severity:high": "escalate", "severity:low": "provide_solution"}
            ),
            "provide_solution": FlowStep(
                name="provide_solution",
                state=FlowState.RESPONSE_GENERATION,
                handler=self._handle_technical_solution,
                next_steps=["verify_resolution"]
            ),
            "escalate": FlowStep(
                name="escalate",
                state=FlowState.PROCESSING,
                handler=self._handle_escalation,
                next_steps=["follow_up"]
            ),
            "verify_resolution": FlowStep(
                name="verify_resolution",
                state=FlowState.FOLLOW_UP,
                handler=self._handle_resolution_verification,
                next_steps=["ending", "diagnose_issue"],
                conditions={"intent:unresolved": "diagnose_issue", "intent:resolved": "ending"}
            ),
            "follow_up": FlowStep(
                name="follow_up",
                state=FlowState.FOLLOW_UP,
                handler=self._handle_follow_up,
                next_steps=["ending"]
            ),
            "ending": FlowStep(
                name="ending",
                state=FlowState.ENDING,
                handler=self._handle_ending,
                next_steps=[]
            )
        }
        return steps
    
    def _create_general_assistant_flow(self) -> Dict[str, FlowStep]:
        """Create general assistant conversation flow"""
        steps = {
            "greeting": FlowStep(
                name="greeting",
                state=FlowState.GREETING,
                handler=self._handle_greeting,
                next_steps=["understand_request"]
            ),
            "understand_request": FlowStep(
                name="understand_request",
                state=FlowState.INFORMATION_GATHERING,
                handler=self._handle_request_understanding,
                next_steps=["process_request"]
            ),
            "process_request": FlowStep(
                name="process_request",
                state=FlowState.PROCESSING,
                handler=self._handle_request_processing,
                next_steps=["provide_response"]
            ),
            "provide_response": FlowStep(
                name="provide_response",
                state=FlowState.RESPONSE_GENERATION,
                handler=self._handle_response_provision,
                next_steps=["follow_up"]
            ),
            "follow_up": FlowStep(
                name="follow_up",
                state=FlowState.FOLLOW_UP,
                handler=self._handle_follow_up,
                next_steps=["understand_request", "ending"],
                conditions={"intent:more_questions": "understand_request", "intent:done": "ending"}
            ),
            "ending": FlowStep(
                name="ending",
                state=FlowState.ENDING,
                handler=self._handle_ending,
                next_steps=[]
            )
        }
        return steps
    
    async def _handle_greeting(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle greeting step"""
        return {
            "response": "Hello! How can I assist you today?",
            "intent": "greeting",
            "complete": True
        }
    
    async def _handle_issue_identification(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle issue identification step"""
        user_message = context.get("user_message", "")
        return {
            "response": "I understand you need help. Can you provide more details about your issue?",
            "intent": "inquiry",
            "entities": {"issue_type": "general"},
            "complete": False
        }
    
    async def _handle_detail_gathering(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle detail gathering step"""
        return {
            "response": "Thank you for the details. Let me process this information.",
            "intent": "processing",
            "complete": True
        }
    
    async def _handle_solution_provision(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle solution provision step"""
        return {
            "response": "Based on your issue, here's what I recommend...",
            "intent": "solution",
            "complete": True
        }
    
    async def _handle_follow_up(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle follow-up step"""
        return {
            "response": "Is there anything else I can help you with?",
            "intent": "follow_up",
            "complete": False
        }
    
    async def _handle_ending(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle ending step"""
        return {
            "response": "Thank you for contacting us. Have a great day!",
            "intent": "goodbye",
            "complete": True
        }
    
    async def _handle_technical_diagnosis(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle technical diagnosis step"""
        return {
            "response": "Let me diagnose the technical issue you're experiencing.",
            "intent": "diagnosis",
            "entities": {"severity": "low"},
            "complete": True
        }
    
    async def _handle_technical_solution(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle technical solution step"""
        return {
            "response": "Here's the technical solution to resolve your issue.",
            "intent": "technical_solution",
            "complete": True
        }
    
    async def _handle_escalation(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle escalation step"""
        return {
            "response": "I'm escalating this issue to our technical team.",
            "intent": "escalation",
            "complete": True
        }
    
    async def _handle_resolution_verification(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle resolution verification step"""
        return {
            "response": "Has your issue been resolved?",
            "intent": "verification",
            "complete": False
        }
    
    async def _handle_request_understanding(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle request understanding step"""
        return {
            "response": "I understand you need assistance. Let me process your request.",
            "intent": "understanding",
            "complete": True
        }
    
    async def _handle_request_processing(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle request processing step"""
        return {
            "response": "Processing your request...",
            "intent": "processing",
            "complete": True
        }
    
    async def _handle_response_provision(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handle response provision step"""
        return {
            "response": "Here's the information you requested.",
            "intent": "response",
            "complete": True
        }
