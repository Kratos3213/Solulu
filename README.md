# Solulu - AI Emotional Support Chatbot with NLU

A sophisticated chatbot application powered by Google Gemini Pro that understands and responds to user emotions while maintaining detailed conversation history and emotion analytics.

## Features

✨ **Natural Language Understanding (NLU)**
- Advanced emotion detection using Gemini Pro
- Sentiment analysis (positive/negative/neutral)
- Concern identification and categorization
- Emotion intensity tracking

💾 **User Response Storage**
- Saves all conversations per user
- Tracks emotion data over time
- Stores identified concerns and topics
- JSON-based data persistence

📊 **Analytics Dashboard**
- Real-time emotion visualization
- Sentiment distribution analysis
- Topic and concern tracking
- Download conversation history
- User data management

🔗 **Full Integration**
- Python backend with Flask API
- Web-based chat interface
- RESTful endpoints for all operations
- CORS-enabled for web integration

## Project Structure

```
SOLULU/
├── chatbot.py              # Core chatbot with Gemini Pro integration
├── app.py                  # Flask backend API
├── requirements.txt        # Python dependencies
├── index.html             # Main website with chat widget
├── analytics.html         # User analytics dashboard
├── style.css              # Website styling
├── script.js              # Website JavaScript
├── data/                  # User data storage (auto-created)
│   ├── user_*_responses.json
│   ├── user_*_emotions.json
│   └── user_*_conversations.json
└── README.md              # This file
```

## Installation

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Your Gemini Pro API Key

- Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
- Create a new API key
- Copy your API key

### 3. Configure API Key

Open `chatbot.py` and replace:
```python
genai.configure(api_key="YOUR_GEMINI_API_KEY")
```

With your actual API key.

## Running the Application

### 1. Start the Flask Backend

```bash
python app.py
```

The server will start on `http://localhost:5000`

You should see:
```
Running on http://127.0.0.1:5000
```

### 2. Open the Website

- Open `index.html` in your browser
- Click "Try Solulu" to start chatting
- The chat will connect to the backend automatically

### 3. View Analytics

- Open `analytics.html` in your browser
- Enter a user ID to view their analytics
- See emotion trends, concerns, and conversation history

## API Endpoints

### Send Chat Message
```bash
POST /api/chat
{
    "message": "I'm feeling anxious",
    "user_id": "user123"
}
```

Response:
```json
{
    "response": "I understand you're feeling anxious. Would you like to talk about what's triggering these feelings?",
    "emotions": {
        "primary_emotion": "anxiety",
        "secondary_emotions": ["worry", "tension"],
        "emotion_intensity": 7,
        "sentiment": "negative",
        "concerns": ["work stress", "uncertainty"]
    },
    "timestamp": "2025-02-08T..."
}
```

### Get Emotion Summary
```bash
GET /api/emotion-summary/<user_id>
```

### Get Conversation History
```bash
GET /api/conversation-history/<user_id>
```

### Get Detailed User Analysis
```bash
GET /api/user-analysis/<user_id>
```

### Download User Data
```bash
GET /api/emotion-log/<user_id>
```

### Reset User Data
```bash
POST /api/reset-user/<user_id>
```

## Understanding the Chatbot

### How Emotion Detection Works

1. **Input**: User sends a message
2. **Analysis**: Gemini Pro analyzes the message for:
   - Primary emotion (main feeling)
   - Secondary emotions (supporting feelings)
   - Emotion intensity (1-10 scale)
   - Sentiment (positive/negative/neutral)
   - Identified concerns
3. **Response**: Empathetic response generated based on emotion context
4. **Storage**: Everything saved for future reference

### Data Files

Each user's data is stored in JSON format:

**Conversations** (`user_*_conversations.json`):
```json
[
    {"role": "user", "content": "I'm feeling sad", "timestamp": "..."},
    {"role": "assistant", "content": "I hear you...", "timestamp": "..."}
]
```

**Emotions** (`user_*_emotions.json`):
```json
[
    {
        "timestamp": "...",
        "user_message": "I'm feeling sad",
        "emotions": {...},
        "bot_response": "I hear you..."
    }
]
```

## Using with the Website

The chatbot is fully integrated into your Solulu website:

1. User clicks "Try Solulu" button
2. Chat widget opens
3. Messages are sent to the backend API
4. Responses are displayed with emotion visualization
5. All data is automatically saved

## Troubleshooting

### "Connection refused" Error
- ✅ Make sure Flask server is running: `python app.py`
- ✅ Check that port 5000 is available
- ✅ Verify CORS is enabled (it is by default)

### "API Key Error"
- ✅ Check your Gemini API key is correct
- ✅ Verify API key is set in `chatbot.py`
- ✅ Ensure you have API quota

### Chat Not Sending Messages
- ✅ Open browser console (F12) to check for errors
- ✅ Verify backend is responding: `http://localhost:5000/api/health`
- ✅ Check network tab in browser DevTools

### Data Not Saving
- ✅ Check that `data/` folder exists
- ✅ Verify write permissions on the data folder
- ✅ Check backend console for errors

## Advanced Usage

### Using Different User IDs

Store conversations separately per user:

```javascript
// In browser console
const userId = "john_doe_123";
localStorage.setItem('solulu_user_id', userId);
```

### Bulk Export User Data

```bash
# Get all data for user
curl http://localhost:5000/api/user-analysis/john_doe_123 > john_data.json
```

### Analyzing Patterns

Use the data files to find patterns:

```python
import json

with open('data/user_john_doe_123_emotions.json') as f:
    emotions = json.load(f)
    
# Find most common emotion
from collections import Counter
emotions_list = [e['emotions']['primary_emotion'] for e in emotions]
print(Counter(emotions_list).most_common(3))
```

## Security Notes

⚠️ **Important for Production**:
- Never hardcode API keys (use environment variables)
- Implement user authentication
- Add database encryption for sensitive data
- Validate/sanitize user inputs
- Implement rate limiting
- Add HTTPS for production

## Limitations

- Gemini Pro free tier has rate limits
- Large conversation histories may impact response time
- Emotion detection is AI-based (not 100% accurate)
- Not a replacement for professional mental health services

## Support

For issues or questions:
1. Check troubleshooting section
2. Review browser console (F12)
3. Check server logs in terminal
4. Verify all dependencies are installed

## License

This project uses Google Gemini Pro API. See Google's terms for API usage.

## Next Steps

1. Deploy to production (Heroku, AWS, etc.)
2. Add user authentication
3. Implement database (PostgreSQL, MongoDB)
4. Add email notifications
5. Create mobile app
6. Integrate with messaging platforms (WhatsApp, Telegram)

---

Made with ❤️ for emotional wellness.
