# Restaurant AI Assistant

A smart chatbot system that helps customers with restaurant menu inquiries and information using natural language processing.

![Restaurant AI Assistant Interface](assets/screenshot.png)

## Features

- 🤖 Interactive AI Chat Interface
- 🍽️ Dynamic Menu Information
- 🔍 Natural Language Understanding
- 💬 Context-Aware Responses
- 🌐 Web-Based Interface

## Technology Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML, JavaScript
- **AI/ML**: 
  - LangChain for agent orchestration
  - Google Gemini for language model
- **UI**: Clean, responsive design

## Project Structure

```
smart-restaurant/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── agents/
│   │   └── restaurant_agent.py  # AI agent implementation
│   ├── config/
│   │   └── llm_config.py    # LLM configuration
│   ├── templates/
│   │   └── index.html       # Web interface template
│   └── tools/
│       └── menu_tool.py     # Menu handling utilities
└── requirements.txt         # Project dependencies
```

## Setup

1. Clone the repository:
```bash
git clone [repository-url]
cd smart-restaurant
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
Create a `.env` file in the root directory with:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

4. Run the application:
```bash
uvicorn app.main:app --reload
```

5. Access the application:
Open your browser and navigate to `http://localhost:8000`

## Usage

1. Open the web interface in your browser
2. Type your question in the input field (e.g., "What's on the lunch menu?")
3. Click Send or press Enter
4. The AI assistant will respond with relevant menu information

Example queries:
- "What's for breakfast?"
- "Show me the dinner options"
- "What's in the lunch menu?"

## API Endpoints

### POST /api/chat
Handles chat interactions with the AI assistant.

Request body:
```json
{
    "message": "What's on the lunch menu?"
}
```

Response:
```json
{
    "reply": "For lunch, we offer...",
    "status": "success"
}
```

## Development

To contribute to this project:

1. Create a new branch for your feature
2. Make your changes
3. Submit a pull request

## Error Handling

The application includes robust error handling:
- Input validation
- Timeout protection
- Fallback responses
- Detailed logging

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- FastAPI for the web framework
- LangChain for AI agent capabilities
- Google Gemini for language model capabilities