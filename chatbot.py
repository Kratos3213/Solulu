import google.generativeai as genai
import json
import os
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

# Configure Gemini if API key available (read from env)
GEMINI_API_KEY = os.getenv('AIzaSyA-_Rp7NlGMto_TeMYTRJZelxmYwUcjN2M')
if GEMINI_API_KEY:
    try:
        genai.configure(api_key=GEMINI_API_KEY)
    except Exception as _:
        # If configuration fails, we'll continue and use a local fallback
        print("Warning: failed to configure Gemini client, local fallback will be used.")
else:
    print("GEMINI_API_KEY not set — local fallback NLU will be used.")

class EmotionUnderstandingChatbot:
    """
    NLU Chatbot for emotion understanding using Gemini Pro
    Saves user responses for analysis
    """
    
    @staticmethod
    def _get_supported_model():
        """Attempt to find and return a supported Gemini model name.
        
        Calls genai.list_models() and filters for models that support
        generateContent. Returns the first supported model name, or None
        if no models are available or list_models() fails.
        """
        try:
            all_models = genai.list_models()
            # Iterate through models and find first one that supports generateContent
            for model in all_models:
                # model may be a ModelInfo object with a 'name' attribute; handle both dict and object
                model_name = model.get('name') if isinstance(model, dict) else getattr(model, 'name', None)
                supported_methods = model.get('supported_generation_methods') if isinstance(model, dict) else getattr(model, 'supported_generation_methods', [])
                
                if model_name and 'generateContent' in supported_methods:
                    # Extract just the model name (e.g. 'gemini-pro' from 'models/gemini-pro')
                    if '/' in model_name:
                        model_name = model_name.split('/')[-1]
                    print(f"Auto-detected supported model: {model_name}")
                    return model_name
        except Exception as e:
            print(f"Warning: could not list models: {e}")
        return None
    
    def __init__(self, user_id="default"):
        self.user_id = user_id
        # Try to initialize Gemini model; if unavailable, fall back to local NLU
        model_name = self._get_supported_model() or 'gemini-pro'  # Fall back to gemini-pro if detection fails
        try:
            self.model = genai.GenerativeModel(model_name)
        except Exception:
            self.model = None
            if GEMINI_API_KEY:
                print(f"Warning: Gemini model initialization failed for '{model_name}' — using local fallback NLU.")
            else:
                print("Gemini not configured — using local fallback NLU.")
        self.conversation_history = []
        self.emotion_log = []
        self.responses_file = f"data/user_{user_id}_responses.json"
        self.emotions_file = f"data/user_{user_id}_emotions.json"
        self.conversation_file = f"data/user_{user_id}_conversations.json"
        
        # Create data directory if not exists
        Path("data").mkdir(exist_ok=True)
        self.load_previous_data()
    
    def load_previous_data(self):
        """Load previous conversations and emotions"""
        if os.path.exists(self.conversation_file):
            with open(self.conversation_file, 'r') as f:
                self.conversation_history = json.load(f)
    
    def analyze_emotions(self, user_message):
        """Analyze emotions in user message using Gemini"""
        emotion_prompt = f"""
        Analyze the emotions and emotional state in this user message. 
        Respond in JSON format with:
        - primary_emotion: main emotion detected
        - secondary_emotions: list of other emotions
        - emotion_intensity: 1-10 scale
        - sentiment: positive/negative/neutral
        - concerns: list of potential concerns or problems
        
        User message: "{user_message}"
        
        Respond ONLY with valid JSON, no other text.
        """
        
        # First try using Gemini model if available
        if getattr(self, 'model', None):
            try:
                response = self.model.generate_content(emotion_prompt)
                emotion_data = json.loads(response.text)
                return emotion_data
            except Exception as e:
                print(f"Error analyzing emotions via Gemini: {e}")
                print("Falling back to local NLU.")

        # Local fallback NLU (keyword-based heuristic)
        return self._local_fallback_emotion_analysis(user_message)

    def _local_fallback_emotion_analysis(self, text):
        """Simple keyword-based fallback to detect basic emotions and sentiment.

        This ensures the chatbot still provides useful emotion labels when Gemini
        is unavailable or misconfigured.
        """
        t = text.lower()
        keywords = {
            'anxiety': ['anxious', 'anxiety', 'nervous', 'panic', 'worry', 'worried'],
            'sadness': ['sad', 'down', 'depressed', 'unhappy', 'tear'],
            'joy': ['happy', 'joy', 'glad', 'excited', 'elated', 'great'],
            'anger': ['angry', 'mad', 'furious', 'annoyed', 'irritat'],
            'fear': ['scared', 'fear', 'terrified', 'afraid'],
            'surprise': ['surprised', 'shocked', 'astonished'],
            'calm': ['calm', 'relaxed', 'peaceful', 'okay']
        }

        primary = 'neutral'
        secondary = []
        intensity = 5
        sentiment = 'neutral'
        concerns = []

        # detect emotions
        for emo, kwlist in keywords.items():
            for kw in kwlist:
                if kw in t:
                    secondary.append(emo)
                    if primary == 'neutral':
                        primary = emo
                    # simple intensity heuristic
                    intensity += 1
                    break

        # sentiment heuristic
        if any(w in t for w in ['good', 'great', 'happy', 'glad', 'excited', 'relieved']):
            sentiment = 'positive'
        if any(w in t for w in ['sad', 'depressed', 'angry', 'worried', 'anxious', 'stressed', 'overwhelmed']):
            sentiment = 'negative'

        # simple concerns extraction (phrases)
        possible_concerns = ['work', 'job', 'relationship', 'family', 'money', 'health', 'school', 'study', 'friend']
        for p in possible_concerns:
            if p in t:
                concerns.append(p)

        # normalize intensity bounds
        intensity = max(1, min(10, intensity))

        return {
            "primary_emotion": primary if primary else 'unknown',
            "secondary_emotions": list(set(secondary)),
            "emotion_intensity": intensity,
            "sentiment": sentiment,
            "concerns": concerns
        }
    
    def get_empathetic_response(self, user_message):
        """Generate empathetic response using conversation context"""
        
        # Analyze emotions first
        emotion_data = self.analyze_emotions(user_message)
        
        # Build context from conversation history
        context = "\n".join([f"{msg['role']}: {msg['content']}" for msg in self.conversation_history[-10:]])
        
        system_prompt = """You are Solulu, an empathetic AI emotional companion. Your role is to:
        1. Listen and understand the user's emotions
        2. Provide supportive, non-judgmental responses
        3. Ask clarifying questions to better understand their concerns
        4. Offer gentle guidance and coping strategies
        5. NEVER provide medical or psychiatric advice
        6. Be warm, understanding, and genuinely caring
        
        Keep responses concise (2-3 sentences) and warm."""
        
        chat_prompt = f"""
        {system_prompt}
        
        Previous conversation:
        {context}
        
        Detected emotions: {emotion_data.get('primary_emotion')}
        Detected concerns: {', '.join(emotion_data.get('concerns', []))}
        
        User: {user_message}
        
        Solulu (respond with empathy and understanding):
        """
        
        try:
            response = self.model.generate_content(chat_prompt)
            bot_response = response.text.strip()
            return bot_response, emotion_data
        except Exception as e:
            return "I'm here to listen. Please tell me more about what you're feeling.", emotion_data
    
    def save_response(self, user_message, bot_response, emotion_data):
        """Save user response and emotion data"""
        
        timestamp = datetime.now().isoformat()
        
        # Add to conversation history
        self.conversation_history.append({
            "role": "user",
            "content": user_message,
            "timestamp": timestamp
        })
        self.conversation_history.append({
            "role": "assistant",
            "content": bot_response,
            "timestamp": timestamp
        })
        
        # Add emotion data
        emotion_entry = {
            "timestamp": timestamp,
            "user_message": user_message,
            "emotions": emotion_data,
            "bot_response": bot_response
        }
        self.emotion_log.append(emotion_entry)
        
        # Save to files
        self._save_to_file(self.conversation_file, self.conversation_history)
        self._save_to_file(self.emotions_file, self.emotion_log)
    
    def _save_to_file(self, filepath, data):
        """Save data to JSON file"""
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def get_emotion_summary(self):
        """Get summary of user's emotions over time"""
        if not self.emotion_log:
            return "No emotion data collected yet."
        
        emotions_count = {}
        concerns_list = []
        
        for entry in self.emotion_log:
            emotions = entry['emotions']
            primary = emotions.get('primary_emotion', 'unknown')
            emotions_count[primary] = emotions_count.get(primary, 0) + 1
            concerns_list.extend(emotions.get('concerns', []))
        
        summary = {
            "total_conversations": len(self.emotion_log),
            "primary_emotions": emotions_count,
            "identified_concerns": list(set(concerns_list)),
            "emotion_pattern": self._analyze_emotion_pattern()
        }
        
        return summary
    
    def _analyze_emotion_pattern(self):
        """Analyze emotion patterns over time"""
        if len(self.emotion_log) < 2:
            return "Not enough data"
        
        recent_emotions = [e['emotions']['primary_emotion'] for e in self.emotion_log[-5:]]
        return recent_emotions
    
    def chat(self, user_message):
        """Main chat function"""
        bot_response, emotion_data = self.get_empathetic_response(user_message)
        self.save_response(user_message, bot_response, emotion_data)
        
        return {
            "response": bot_response,
            "emotions": emotion_data,
            "timestamp": datetime.now().isoformat()
        }


if __name__ == "__main__":
    # Example usage
    chatbot = EmotionUnderstandingChatbot(user_id="test_user")
    
    print("=== Solulu - Emotional Support Chatbot ===")
    print("Type 'quit' to exit, 'summary' for emotion summary\n")
    
    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() == 'quit':
            print("Thank you for talking with me. Take care!")
            break
        
        if user_input.lower() == 'summary':
            summary = chatbot.get_emotion_summary()
            print(json.dumps(summary, indent=2))
            continue
        
        if not user_input:
            continue
        
        result = chatbot.chat(user_input)
        print(f"\nSolulu: {result['response']}")
        print(f"Emotion detected: {result['emotions']['primary_emotion']}\n")
