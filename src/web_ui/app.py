"""
FastAPI application for chatbot web UI
"""

from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import json
import uuid
from typing import Dict, Any
import asyncio

def create_app() -> FastAPI:
    """Create and configure the FastAPI application"""
    
    # Create FastAPI app
    app = FastAPI(
        title="AI Chatbot Exploration",
        description="Web interface for testing AI chatbot capabilities",
        version="1.0.0"
    )
    
    # Initialize chatbot core later (lazy loading)
    chatbot = None
    
    # Setup templates and static files
    import os
    template_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "web_ui", "templates")
    templates = Jinja2Templates(directory=template_dir)
    
    # Store active connections for WebSocket
    active_connections: Dict[str, WebSocket] = {}
    
    @app.get("/", response_class=HTMLResponse)
    async def get_chat_page(request: Request):
        """Serve the main chat interface"""
        return templates.TemplateResponse("chat.html", {"request": request})
    
    @app.post("/api/chat")
    async def chat_endpoint(request: Request):
        """Handle chat messages via REST API"""
        data = await request.json()
        
        user_message = data.get("message", "")
        provider = data.get("provider", "openai")
        
        # Simple mock response for now
        mock_response = f"Mock response from {provider}: I received your message '{user_message}'. Full chatbot integration coming soon!"
        
        return {
            "response": mock_response,
            "intent": "mock",
            "entities": {},
            "flow_state": {"state": "mock"},
            "provider": provider
        }
    
    @app.post("/api/clear_session")
    async def clear_session_endpoint(request: Request):
        """Clear conversation session"""
        return {"success": True}
    
    @app.get("/api/providers")
    async def get_providers():
        """Get available LLM providers"""
        return {
            "providers": [
                {"name": "openai", "display_name": "OpenAI GPT"},
                {"name": "anthropic", "display_name": "Anthropic Claude"}
            ]
        }
    
    @app.get("/api/domains")
    async def get_domains():
        """Get available conversation domains"""
        return {
            "domains": [
                {"name": "general_assistant", "display_name": "General Assistant"},
                {"name": "customer_service", "display_name": "Customer Service"},
                {"name": "technical_support", "display_name": "Technical Support"}
            ]
        }
    
    @app.get("/api/health")
    async def health_check():
        """Health check endpoint"""
        return {
            "status": "healthy",
            "config_valid": True,
            "active_connections": len(active_connections)
        }
    
    return app
