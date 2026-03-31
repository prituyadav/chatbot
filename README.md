# AI Chatbot Exploration

A comprehensive conversational AI project demonstrating integration of multiple LLM APIs (OpenAI GPT and Anthropic Claude) with domain-specific conversational flows, intent detection, context management, and response automation.

## 🚀 Features

### Core Capabilities
- **Multi-LLM Support**: Seamless integration with OpenAI GPT and Anthropic Claude
- **Intent Detection**: Rule-based intent recognition with 7+ pattern types
- **Entity Extraction**: Automatic extraction of severity, issue types, contact info
- **Context Management**: Persistent conversation history and state tracking
- **Domain-Specific Flows**: Tailored conversation patterns for different use cases
- **Response Automation**: Intelligent response formatting and enhancement

### NLP Pipeline
- **Text Classification**: ML-based sentiment and category classification
- **Speech-to-Text**: Voice input processing with multiple recognition engines
- **Text-to-Speech**: Natural voice output synthesis
- **Voice-Enabled Interactions**: Complete voice assistant capabilities

### Web Interface
- **Modern UI**: Clean, responsive web interface for testing
- **Real-time Chat**: WebSocket support for live conversations
- **Testing Suite**: Individual component testing and validation
- **Demo Showcase**: Interactive demonstrations of different domains

## 📁 Project Structure

```
chatbots/
├── src/
│   ├── __init__.py
│   ├── config.py                 # Configuration management
│   ├── chatbot_core.py          # Main chatbot integration
│   ├── intent_detection.py     # Intent and entity detection
│   ├── response_automation.py  # Response formatting
│   ├── nlp_pipeline.py         # Text/speech processing
│   ├── llm_providers/          # LLM API integrations
│   │   ├── __init__.py
│   │   ├── base_provider.py
│   │   ├── openai_provider.py
│   │   └── anthropic_provider.py
│   ├── conversation/            # Conversation management
│   │   ├── __init__.py
│   │   ├── context_manager.py
│   │   ├── flow_manager.py
│   │   └── domain_flows.py
│   └── web_ui/                 # Web interface
│       ├── __init__.py
│       ├── app.py              # FastAPI application
│       ├── routes.py           # API routes
│       └── templates/          # HTML templates
│           ├── chat.html
│           ├── test.html
│           └── demo.html
├── main.py                     # Application entry point
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
└── README.md                  # This file
```

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- OpenAI API key
- Anthropic API key (optional)

### Setup Steps

1. **Clone or download the project**
   ```bash
   cd chatbots
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` file with your API keys:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   ```

5. **Run the application**
   ```bash
   python main.py
   ```

6. **Open your browser**
   Navigate to `http://localhost:8000`

## 🌐 Web Interface

### Main Chat Interface (`/`)
- Interactive chat with real-time responses
- Switch between LLM providers (OpenAI/Anthropic)
- Select conversation domains
- View intent detection and entity extraction

### Testing Suite (`/test`)
- Test individual components
- Intent detection validation
- Text classification testing
- Voice processing demo
- API health checks

### Demo Showcase (`/demo`)
- Multiple domain demonstrations
- Side-by-side comparisons
- Sample interactions
- Feature highlights

## 🎯 Conversation Domains

### 1. General Assistant
- **Purpose**: General-purpose AI assistance
- **Capabilities**: Answering questions, providing information, general help
- **Flow States**: Greeting → Understanding → Processing → Response → Follow-up

### 2. Customer Service
- **Purpose**: Handle customer inquiries and complaints
- **Capabilities**: Issue identification, detail gathering, solution provision
- **Flow States**: Greeting → Issue Identification → Detail Gathering → Solution → Follow-up

### 3. Technical Support
- **Purpose**: Diagnose and resolve technical issues
- **Capabilities**: Technical diagnosis, troubleshooting, escalation
- **Flow States**: Greeting → Diagnosis → Solution/Escalation → Verification → Follow-up

## 🔧 API Endpoints

### REST API
- `POST /api/chat` - Send chat message
- `POST /api/clear_session` - Clear conversation session
- `GET /api/session/{user_id}/{session_id}` - Get conversation summary
- `GET /api/providers` - Get available LLM providers
- `GET /api/domains` - Get available domains
- `GET /api/health` - Health check
- `POST /api/test_intent` - Test intent detection
- `POST /api/test_classification` - Test text classification
- `POST /api/test_voice` - Test voice processing

### WebSocket
- `WS /ws/{user_id}/{session_id}` - Real-time chat communication

## 🧪 Intent Detection

The system recognizes the following intent types:

- **greeting**: Hello, hi, how are you
- **goodbye**: Bye, thank you, see you
- **complaint**: Problem, issue, not working
- **inquiry**: What, how, when, where questions
- **request**: Please, can you, I need
- **technical_support**: Computer, software, hardware issues
- **escalation**: Manager, urgent, speak to human

## 📊 Entity Extraction

Automatically extracts:
- **severity**: high/medium/low priority
- **issue_type**: authentication, billing, logistics, feature_request
- **contact_info**: emails, phone numbers
- **numbers**: Quantities and identifiers

## 🗣️ Voice Features

### Speech-to-Text
- Multiple recognition engines (Google, Sphinx)
- Real-time microphone input
- Audio file processing
- Timeout handling

### Text-to-Speech
- Multiple voice options
- Adjustable speech rate
- File output capability
- Gender selection

## 🔧 Configuration

### Environment Variables
```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-3.5-turbo

# Anthropic Configuration
ANTHROPIC_API_KEY=your_anthropic_api_key
ANTHROPIC_MODEL=claude-3-sonnet-20240229

# General Configuration
DEBUG=True
LOG_LEVEL=INFO
MAX_TOKENS=1000
TEMPERATURE=0.7

# Voice Configuration
SPEECH_RECOGNITION_ENGINE=google
TTS_ENGINE=sapi5
VOICE_RATE=200
```

## 🧪 Development and Testing

### Running Tests
```bash
# Test individual components
curl -X POST http://localhost:8000/api/test_intent \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello, how are you?"}'

# Test chat API
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "I need help with my account",
    "user_id": "test_user",
    "session_id": "test_session",
    "provider": "openai",
    "domain": "customer_service"
  }'
```

### Health Check
```bash
curl http://localhost:8000/api/health
```

## 📈 Performance Considerations

- **Context Limiting**: Maintains last 10 messages for LLM context
- **Async Processing**: Non-blocking API calls
- **Connection Pooling**: Efficient WebSocket management
- **Error Handling**: Comprehensive error recovery
- **Rate Limiting**: Built-in request throttling

## 🚀 Deployment

### Local Development
```bash
python main.py
```

### Production
```bash
# Using gunicorn
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app

# Using Docker (Dockerfile needed)
docker build -t ai-chatbot .
docker run -p 8000:8000 ai-chatbot
```

## 🔮 Future Enhancements

- **Machine Learning Intent Detection**: Replace rule-based with ML models
- **Multi-language Support**: Internationalization and localization
- **Advanced Analytics**: Conversation metrics and insights
- **Integration Hub**: Connect with external systems (CRM, helpdesk)
- **Custom Training**: Domain-specific model fine-tuning
- **Mobile App**: Native mobile applications

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is for educational and demonstration purposes. Please ensure compliance with API provider terms of service.

## 🆘 Support

For issues or questions:
1. Check the health endpoint: `http://localhost:8000/api/health`
2. Review the testing suite: `http://localhost:8000/test`
3. Verify API keys in `.env` file
4. Check dependency installation

## 📊 Resume Alignment

This project demonstrates the following skills mentioned in your resume:

✅ **Integrated LLM APIs (GPT, Claude)** - Multi-provider architecture with seamless switching  
✅ **Domain-specific conversational flows** - Three distinct domains with tailored interaction patterns  
✅ **Intent detection** - Rule-based system with 7+ intent patterns and confidence scoring  
✅ **Context management** - Persistent conversation history with session management  
✅ **Response automation** - Intelligent formatting and contextual enhancements  
✅ **NLP pipelines** - Text classification, speech-to-text, and text-to-speech capabilities  
✅ **Voice-enabled assistant interactions** - Complete voice input/output pipeline  

The project provides a comprehensive foundation for IIT Delhi chatbot development and showcases practical implementation of advanced conversational AI concepts.
