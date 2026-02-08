# 🚀 Solulu Chatbot - Quick Start Guide

## What You Have

A complete **NLU-powered emotional support chatbot** using Google Gemini Pro that:
- ✅ Understands user emotions with NLU (Natural Language Understanding)
- ✅ Saves all user responses with emotion data
- ✅ Provides detailed analytics dashboard
- ✅ Integrates seamlessly with your website

## Step 1: Get Google Gemini API Key (2 minutes)

1. Go to: **https://makersuite.google.com/app/apikey**
2. Click **"Create API Key"**
3. Copy the generated API key
4. Save it safely - you'll need it next

## Step 2: Configure Your API Key (1 minute)

Open `chatbot.py` and find this line:
```python
genai.configure(api_key="YOUR_GEMINI_API_KEY")
```

Replace `"YOUR_GEMINI_API_KEY"` with your actual key:
```python
genai.configure(api_key="sk-abc123xyz...")
```

**Alternative:** Create a `.env` file:
```
GEMINI_API_KEY=your_api_key_here
```

## Step 3: Install Dependencies (2 minutes)

### Windows:
Open Command Prompt and run:
```cmd
pip install -r requirements.txt
```

### Mac/Linux:
Open Terminal and run:
```bash
pip3 install -r requirements.txt
```

## Step 4: Start the Backend Server (1 minute)

### Windows:
Double-click `run.bat` - it will install dependencies and start automatically

OR manually:
```cmd
python app.py
```

### Mac/Linux:
```bash
chmod +x run.sh
./run.sh
```

You should see:
```
Running on http://127.0.0.1:5000
```

✅ **Server is running!**

## Step 5: Start Chatting! (1 minute)

1. Open `index.html` in your browser
2. Click **"Try Solulu"** button
3. Type a message like:
   - "I'm feeling anxious about work"
   - "I had a great day today"
   - "I don't know how to handle this situation"
4. Solulu will respond with empathy and emotion analysis

## Step 6: View Analytics (1 minute)

Open `analytics.html` in your browser to see:
- 📊 All emotions detected
- 💬 Full conversation history
- 📈 Sentiment analysis
- 🎯 Identified concerns and topics
- 📥 Download conversation data

## Testing Everything

### Test 1: Check Backend Health
Open in browser: `http://localhost:5000/api/health`

You should see: `{"status": "ok", "timestamp": "..."}`

### Test 2: Send a Test Message
Open browser console (F12) and run:
```javascript
fetch('http://localhost:5000/api/chat', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({message: "I'm great!", user_id: "default"})
})
.then(r => r.json())
.then(data => console.log(data))
```

### Test 3: Check Analytics
Open `analytics.html` and click "Load User"

## Troubleshooting

### ❌ "Connection refused" error
**Fix:** Make sure backend is running
```cmd
python app.py
```

### ❌ "API Key Error" or "Invalid API key"
**Fix:** Check your API key is correct in `chatbot.py`
- Get new key from: https://makersuite.google.com/app/apikey
- Make sure to copy the FULL key

### ❌ Chat messages not sending
**Fix:** Open browser console (F12) and check for errors
- Is backend running on port 5000?
- Check Network tab to see API responses

### ❌ "ModuleNotFoundError"
**Fix:** Install dependencies again
```cmd
pip install -r requirements.txt
```

## Understanding the Emotion Analysis

When you send a message, Solulu analyzes:

```json
{
    "primary_emotion": "anxiety",           // Main feeling
    "secondary_emotions": ["worry", "fear"],// Other feelings
    "emotion_intensity": 7,                 // 1-10 scale
    "sentiment": "negative",                // pos/neg/neutral
    "concerns": ["work", "uncertainty"]     // Topics identified
}
```

## Where Your Data Is Saved

Each conversation is automatically saved in:
- `data/user_default_conversations.json` - Chat history
- `data/user_default_emotions.json` - All emotion data

You can download this from the analytics dashboard!

## Example Conversations

Try these to see how Solulu responds:

1. **Anxiety:**
   > "I have an important presentation tomorrow and I'm so nervous. I can't sleep."

2. **Happiness:**
   > "Just got promoted at work! I'm so excited and grateful!"

3. **Confusion:**
   > "I'm not sure what career path to take. Everything feels uncertain."

4. **Stress:**
   > "Too many projects, deadlines everywhere. I feel overwhelmed."

## Next Steps

### For Development:
- Modify chatbot.py to change response style
- Customize emotion detection prompts
- Add more analytics features

### For Production:
- Deploy to Heroku, AWS, or similar
- Add user authentication
- Use real database (PostgreSQL, MongoDB)
- Set up HTTPS
- Configure environment variables properly

### For Integration:
- Add to your website (already set up!)
- Integrate with messaging apps
- Create mobile app
- Add more languages

## Command Reference

| Task | Command |
|------|---------|
| Install dependencies | `pip install -r requirements.txt` |
| Start backend | `python app.py` |
| Test health | `curl http://localhost:5000/api/health` |
| View analytics | Open `analytics.html` |
| Download data | Use analytics dashboard |

## File Structure

```
SOLULU/
├── 📄 index.html           ← Main website (chat here)
├── 📄 analytics.html       ← View insights (check here)
├── 🐍 app.py               ← Backend API server
├── 🐍 chatbot.py           ← Core chatbot logic
├── 🐍 config.py            ← Configuration
├── 📋 requirements.txt      ← Dependencies to install
├── 📁 data/                ← Saved conversations
└── 📄 README.md            ← Full documentation
```

## Support

### Common Issues?
1. Make sure Python is installed: `python --version`
2. Check backend is running: `http://localhost:5000/api/health`
3. Verify API key is correct in `chatbot.py`
4. Check browser console (F12) for errors

### Need Help?
- Check [README.md](./README.md) for full documentation
- Review error messages in terminal/console
- Verify all files are in the correct directory

## You're All Set! 🎉

1. ✅ Backend running? (`python app.py`)
2. ✅ Open `index.html` in browser
3. ✅ Click "Try Solulu"
4. ✅ Start chatting!

Enjoy your new emotional support chatbot! 💙

---

**Questions?** Check the full [README.md](./README.md) or review the code comments.

**Ready to customize?** Edit the emotion prompts in `chatbot.py` to change how Solulu responds!
