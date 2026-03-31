"""
Main entry point for AI Chatbot Exploration web application
"""

import uvicorn

def main():
    """Main function to run the web application"""
    
    print("🚀 Starting AI Chatbot Exploration Web UI")
    print("📱 Open your browser and navigate to: http://localhost:8000")
    print("🧪 Test individual components at: http://localhost:8000/test")
    print("🎭 View demo showcase at: http://localhost:8000/demo")
    print("🛑 Press Ctrl+C to stop the server")
    
    uvicorn.run(
        "src.web_ui.app:create_app", 
        host="0.0.0.0", 
        port=8000, 
        reload=True,
        log_level="info",
        factory=True
    )

if __name__ == "__main__":
    main()
