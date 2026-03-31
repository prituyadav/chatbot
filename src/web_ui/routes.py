"""
Additional routes for the web UI
"""

from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from typing import Dict, Any
import json

def setup_routes(app, chatbot, templates):
    """Setup additional routes for the application"""
    
    @app.get("/test", response_class=HTMLResponse)
    async def test_page(request: Request):
        """Test page for chatbot functionality"""
        return templates.TemplateResponse("test.html", {"request": request})
    
    @app.get("/demo", response_class=HTMLResponse)
    async def demo_page(request: Request):
        """Demo page showcasing different domains"""
        return templates.TemplateResponse("demo.html", {"request": request})
    
    @app.post("/api/test_intent")
    async def test_intent_detection(request: Request):
        """Test intent detection"""
        data = await request.json()
        text = data.get("text", "")
        
        from ..intent_detection import IntentDetector
        detector = IntentDetector()
        result = await detector.detect_intent(text)
        
        return result
    
    @app.post("/api/test_classification")
    async def test_text_classification(request: Request):
        """Test text classification"""
        data = await request.json()
        text = data.get("text", "")
        
        from ..nlp_pipeline import NLPPipeline
        pipeline = NLPPipeline()
        result = pipeline.classify_text(text)
        
        return result
    
    @app.post("/api/test_voice")
    async def test_voice_processing(request: Request):
        """Test voice processing"""
        from ..nlp_pipeline import NLPPipeline
        pipeline = NLPPipeline()
        
        # Process voice input
        result = pipeline.process_voice_input()
        
        return result
    
    @app.get("/api/stats")
    async def get_stats():
        """Get application statistics"""
        return {
            "status": "running",
            "features": {
                "llm_providers": 2,
                "conversation_domains": 3,
                "intent_patterns": 7,
                "entity_types": 4
            }
        }
