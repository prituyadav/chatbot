"""
Simple test app to debug the issue
"""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <html>
        <head><title>AI Chatbot Test</title></head>
        <body>
            <h1>🚀 AI Chatbot Exploration</h1>
            <p>Basic test page is working!</p>
            <p>Next step: Add the full chat interface...</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
