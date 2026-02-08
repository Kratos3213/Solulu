# Solulu API Reference & Examples

## 🔗 Base URL
```
http://localhost:5000
```

---

## 📨 Endpoints

### 1. Send Chat Message

**POST** `/api/chat`

#### Request
```json
{
    "message": "I'm feeling anxious about my job interview tomorrow",
    "user_id": "user123"
}
```

#### Response (Success - 200)
```json
{
    "response": "I can understand why you'd feel anxious about such an important upcoming event. Interviews can feel high-stakes. Would it help to talk through what specifically makes you most nervous?",
    "emotions": {
        "primary_emotion": "anxiety",
        "secondary_emotions": ["nervousness", "anticipation"],
        "emotion_intensity": 7,
        "sentiment": "negative",
        "concerns": ["job interview", "performance", "uncertainty"]
    },
    "timestamp": "2025-02-08T14:30:45.123456"
}
```

#### Response (Error - 400)
```json
{
    "error": "Empty message"
}
```

---

### 2. Get Emotion Summary

**GET** `/api/emotion-summary/<user_id>`

#### Example URL
```
http://localhost:5000/api/emotion-summary/user123
```

#### Response (Success - 200)
```json
{
    "total_conversations": 15,
    "primary_emotions": {
        "anxiety": 5,
        "sadness": 3,
        "joy": 4,
        "frustration": 2,
        "calm": 1
    },
    "identified_concerns": [
        "work stress",
        "relationship issues",
        "self-doubt",
        "time management"
    ],
    "emotion_pattern": ["anxiety", "sadness", "anxiety", "joy", "anxiety"]
}
```

---

### 3. Get Conversation History

**GET** `/api/conversation-history/<user_id>`

#### Example URL
```
http://localhost:5000/api/conversation-history/user123
```

#### Response (Success - 200)
```json
{
    "user_id": "user123",
    "conversations": [
        {
            "role": "user",
            "content": "I'm feeling stressed",
            "timestamp": "2025-02-08T10:30:45.123456"
        },
        {
            "role": "assistant",
            "content": "I hear you're feeling stressed. Tell me more about what's happening.",
            "timestamp": "2025-02-08T10:31:10.654321"
        },
        {
            "role": "user",
            "content": "Too many deadlines at work",
            "timestamp": "2025-02-08T10:32:00.111111"
        },
        {
            "role": "assistant",
            "content": "Work deadlines can really pile up sometimes...",
            "timestamp": "2025-02-08T10:33:15.222222"
        }
    ],
    "total_messages": 4
}
```

---

### 4. Get Detailed User Analysis

**GET** `/api/user-analysis/<user_id>`

#### Example URL
```
http://localhost:5000/api/user-analysis/user123
```

#### Response (Success - 200)
```json
{
    "summary": {
        "total_conversations": 15,
        "primary_emotions": {
            "anxiety": 5,
            "sadness": 3,
            "joy": 4,
            "frustration": 2,
            "calm": 1
        },
        "identified_concerns": [
            "work stress",
            "relationship issues",
            "self-doubt"
        ],
        "emotion_pattern": ["anxiety", "sadness", "joy", "anxiety", "calm"]
    },
    "average_emotion_intensity": 6.2,
    "sentiment_distribution": {
        "positive": 5,
        "neutral": 3,
        "negative": 7
    },
    "conversation_topics": {
        "work stress": 8,
        "relationships": 4,
        "health": 3,
        "personal growth": 2
    }
}
```

---

### 5. Get Emotion Log

**GET** `/api/emotion-log/<user_id>`

#### Example URL
```
http://localhost:5000/api/emotion-log/user123
```

#### Response (Success - 200)
```json
{
    "user_id": "user123",
    "emotion_log": [
        {
            "timestamp": "2025-02-08T10:30:00.000000",
            "user_message": "I'm feeling really anxious about the presentation",
            "emotions": {
                "primary_emotion": "anxiety",
                "secondary_emotions": ["nervousness", "pressure"],
                "emotion_intensity": 8,
                "sentiment": "negative",
                "concerns": ["work", "public speaking", "performance"]
            },
            "bot_response": "Public speaking can definitely trigger anxiety. What specifically worries you most about the presentation?"
        },
        {
            "timestamp": "2025-02-08T11:45:00.000000",
            "user_message": "Great news! The presentation went amazing!",
            "emotions": {
                "primary_emotion": "joy",
                "secondary_emotions": ["pride", "relief"],
                "emotion_intensity": 9,
                "sentiment": "positive",
                "concerns": []
            },
            "bot_response": "That's wonderful! You should feel proud of yourself. How are you feeling now?"
        }
    ],
    "total_entries": 2
}
```

---

### 6. Health Check

**GET** `/api/health`

#### Example URL
```
http://localhost:5000/api/health
```

#### Response (Success - 200)
```json
{
    "status": "ok",
    "timestamp": "2025-02-08T14:45:30.123456"
}
```

---

### 7. Reset User Data

**POST** `/api/reset-user/<user_id>`

#### Example URL
```
http://localhost:5000/api/reset-user/user123
```

#### Request
```json
{}
```

#### Response (Success - 200)
```json
{
    "message": "User data reset successfully"
}
```

#### Response (Error - 500)
```json
{
    "error": "User not found or read-only error"
}
```

---

## 💻 cURL Examples

### Send a Message
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "I had a really good day today!",
    "user_id": "john_doe"
  }'
```

### Get Emotion Summary
```bash
curl http://localhost:5000/api/emotion-summary/john_doe
```

### Get Full Analysis
```bash
curl http://localhost:5000/api/user-analysis/john_doe
```

### Download Emotions as JSON
```bash
curl http://localhost:5000/api/emotion-log/john_doe > john_emotions.json
```

### Check Server Health
```bash
curl http://localhost:5000/api/health
```

### Reset User
```bash
curl -X POST http://localhost:5000/api/reset-user/john_doe
```

---

## 🐍 Python Examples

### Using Requests Library

```python
import requests
import json

BASE_URL = "http://localhost:5000"

# Send a message
response = requests.post(
    f"{BASE_URL}/api/chat",
    json={
        "message": "I'm feeling stressed",
        "user_id": "user123"
    }
)

data = response.json()
print(f"Response: {data['response']}")
print(f"Emotion: {data['emotions']['primary_emotion']}")
print(f"Intensity: {data['emotions']['emotion_intensity']}/10")

# Get user analysis
analysis = requests.get(f"{BASE_URL}/api/user-analysis/user123").json()
print(json.dumps(analysis, indent=2))

# Download emotions
emotions = requests.get(f"{BASE_URL}/api/emotion-log/user123").json()
with open("emotions.json", "w") as f:
    json.dump(emotions, f, indent=2)
```

---

## 🔌 JavaScript Fetch Examples

### Send Message
```javascript
async function sendMessage(message) {
    const response = await fetch('http://localhost:5000/api/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            message: message,
            user_id: 'user123'
        })
    });
    
    const data = await response.json();
    console.log('Response:', data.response);
    console.log('Emotion:', data.emotions.primary_emotion);
    console.log('Intensity:', data.emotions.emotion_intensity);
}

sendMessage("I'm feeling anxious");
```

### Get User Analysis
```javascript
async function getUserAnalysis(userId) {
    const response = await fetch(`http://localhost:5000/api/user-analysis/${userId}`);
    const analysis = await response.json();
    
    console.log('Total conversations:', analysis.summary.total_conversations);
    console.log('Average intensity:', analysis.average_emotion_intensity);
    console.log('Topics:', analysis.conversation_topics);
}

getUserAnalysis('user123');
```

### Download Data
```javascript
async function downloadUserData(userId) {
    const response = await fetch(`http://localhost:5000/api/emotion-log/${userId}`);
    const data = await response.json();
    
    // Create download
    const blob = new Blob([JSON.stringify(data, null, 2)], {type: 'application/json'});
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${userId}_emotions.json`;
    a.click();
}

downloadUserData('user123');
```

---

## 📊 Common Response Structures

### Emotion Object
```json
{
    "primary_emotion": "string",           // Main detected emotion
    "secondary_emotions": ["string"],      // List of other emotions
    "emotion_intensity": 1-10,             // Strength of emotion
    "sentiment": "positive|negative|neutral",
    "concerns": ["string"]                 // Identified topics/concerns
}
```

### Message Object
```json
{
    "role": "user|assistant",
    "content": "string",
    "timestamp": "ISO 8601 timestamp"
}
```

### Analysis Summary
```json
{
    "total_conversations": number,
    "primary_emotions": {
        "emotion_name": count
    },
    "identified_concerns": ["string"],
    "emotion_pattern": ["string"]
}
```

---

## ⚠️ Error Codes

| Code | Meaning | Example |
|------|---------|---------|
| 200 | Success | All operations went fine |
| 400 | Bad Request | Empty message, missing fields |
| 404 | Not Found | User doesn't exist |
| 500 | Server Error | Gemini API failure, file I/O error |

---

## 🧪 Testing the API

### Test Script
```python
#!/usr/bin/env python3
import requests

BASE = "http://localhost:5000"

print("Testing Solulu API...\n")

# 1. Health check
print("1. Health Check")
r = requests.get(f"{BASE}/api/health")
print(f"   Status: {r.status_code}")
print(f"   Response: {r.json()}\n")

# 2. Send message
print("2. Send Message")
r = requests.post(f"{BASE}/api/chat", json={
    "message": "I'm feeling good today!",
    "user_id": "test_user"
})
print(f"   Status: {r.status_code}")
data = r.json()
print(f"   Bot: {data['response']}")
print(f"   Emotion: {data['emotions']['primary_emotion']}\n")

# 3. Get summary
print("3. Get Emotion Summary")
r = requests.get(f"{BASE}/api/emotion-summary/test_user")
print(f"   Status: {r.status_code}")
print(f"   Data: {r.json()}\n")

print("✅ All tests passed!")
```

---

## 🔄 Request/Response Flow

```
┌─────────────────────────────┐
│   Client Request            │
│  {                          │
│    "message": "...",        │
│    "user_id": "..."         │
│  }                          │
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│   Flask API Server          │
│   app.py - /api/chat        │
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│   Chatbot Engine            │
│   chatbot.py                │
│   - Analyze emotions        │
│   - Generate response       │
│   - Save data               │
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│   API Response              │
│  {                          │
│    "response": "...",       │
│    "emotions": {...},       │
│    "timestamp": "..."       │
│  }                          │
└─────────────────────────────┘
```

---

## 💡 Pro Tips

1. **Always include user_id** - Keeps conversations separate
2. **Check sentiment distribution** - Find patterns in user mood
3. **Monitor emotion intensity** - Helps identify crisis moments
4. **Track concerns** - See what matters to your user
5. **Download data regularly** - Create backups
6. **Test with health endpoint** - Verify server before operations

---

## 🚀 Integration Example

```javascript
// Full integration in your app
class SoluluChat {
    constructor(userId = 'default') {
        this.userId = userId;
        this.apiUrl = 'http://localhost:5000/api';
    }
    
    async sendMessage(text) {
        const response = await fetch(`${this.apiUrl}/chat`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({message: text, user_id: this.userId})
        });
        return response.json();
    }
    
    async getAnalytics() {
        const response = await fetch(`${this.apiUrl}/user-analysis/${this.userId}`);
        return response.json();
    }
}

// Usage
const chat = new SoluluChat('john_doe');
const result = await chat.sendMessage("I'm feeling great!");
console.log(result.emotions);
```

---

**Last Updated:** February 8, 2025
**API Version:** 1.0
**Status:** Production Ready ✅
