from flask import Flask, request, jsonify
from flask_cors import CORS
from chatbot import EmotionUnderstandingChatbot
import json
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Store chatbot instances per user session
chatbots = {}

def get_user_chatbot(user_id="default"):
    """Get or create chatbot for user"""
    if user_id not in chatbots:
        chatbots[user_id] = EmotionUnderstandingChatbot(user_id=user_id)
    return chatbots[user_id]


@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    data = request.json
    user_message = data.get('message', '').strip()
    user_id = data.get('user_id', 'default')
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    try:
        chatbot = get_user_chatbot(user_id)
        result = chatbot.chat(user_message)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/emotion-summary/<user_id>', methods=['GET'])
def emotion_summary(user_id="default"):
    """Get emotion summary for user"""
    try:
        chatbot = get_user_chatbot(user_id)
        summary = chatbot.get_emotion_summary()
        return jsonify(summary), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/conversation-history/<user_id>', methods=['GET'])
def get_conversation_history(user_id="default"):
    """Get full conversation history"""
    try:
        chatbot = get_user_chatbot(user_id)
        return jsonify({
            'user_id': user_id,
            'conversations': chatbot.conversation_history,
            'total_messages': len(chatbot.conversation_history)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/emotion-log/<user_id>', methods=['GET'])
def get_emotion_log(user_id="default"):
    """Get detailed emotion log"""
    try:
        chatbot = get_user_chatbot(user_id)
        return jsonify({
            'user_id': user_id,
            'emotion_log': chatbot.emotion_log,
            'total_entries': len(chatbot.emotion_log)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/user-analysis/<user_id>', methods=['GET'])
def user_analysis(user_id="default"):
    """Get detailed user analysis"""
    try:
        chatbot = get_user_chatbot(user_id)
        summary = chatbot.get_emotion_summary()
        
        # Calculate additional statistics
        if chatbot.emotion_log:
            avg_intensity = sum(e['emotions'].get('emotion_intensity', 5) 
                              for e in chatbot.emotion_log) / len(chatbot.emotion_log)
            
            sentiment_count = {}
            for entry in chatbot.emotion_log:
                sentiment = entry['emotions'].get('sentiment', 'neutral')
                sentiment_count[sentiment] = sentiment_count.get(sentiment, 0) + 1
            
            analysis = {
                'summary': summary,
                'average_emotion_intensity': round(avg_intensity, 1),
                'sentiment_distribution': sentiment_count,
                'conversation_topics': extract_topics(chatbot.emotion_log)
            }
        else:
            analysis = {'message': 'No data yet'}
        
        return jsonify(analysis), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/reset-user/<user_id>', methods=['POST'])
def reset_user(user_id="default"):
    """Reset user data"""
    try:
        if user_id in chatbots:
            del chatbots[user_id]
        
        # Delete data files
        data_dir = "data"
        if os.path.exists(f"{data_dir}/user_{user_id}_responses.json"):
            os.remove(f"{data_dir}/user_{user_id}_responses.json")
        if os.path.exists(f"{data_dir}/user_{user_id}_emotions.json"):
            os.remove(f"{data_dir}/user_{user_id}_emotions.json")
        if os.path.exists(f"{data_dir}/user_{user_id}_conversations.json"):
            os.remove(f"{data_dir}/user_{user_id}_conversations.json")
        
        return jsonify({'message': 'User data reset successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check"""
    return jsonify({'status': 'ok', 'timestamp': datetime.now().isoformat()}), 200


@app.route('/api/diagnostics', methods=['GET'])
def diagnostics():
    """Return diagnostics about Gemini configuration and available models.

    Useful to verify ADC (service account) or API key configuration and to
    attempt to list available models supported by the installed client.
    """
    info = {
        'gemini_api_key_set': bool(os.getenv('GEMINI_API_KEY')),
        'google_application_credentials': os.getenv('GOOGLE_APPLICATION_CREDENTIALS') or None,
    }

    # Attempt to list models via the Google generative AI client if available
    try:
        if hasattr(genai, 'list_models'):
            models = genai.list_models()
            # models may be a list of dict-like items
            try:
                info['models'] = [m.get('name') if isinstance(m, dict) else str(m) for m in models]
            except Exception:
                info['models'] = [str(m) for m in models]
        else:
            info['models_error'] = 'genai.list_models not available in this client version.'
    except Exception as e:
        info['models_error'] = str(e)

    # Optional guidance
    guidance = []
    if not info['gemini_api_key_set'] and not info['google_application_credentials']:
        guidance.append('No GEMINI_API_KEY or GOOGLE_APPLICATION_CREDENTIALS detected. Set one to enable Gemini API access.')
    if info.get('models_error'):
        guidance.append('Model listing failed; check ADC or API key, and ensure client library supports list_models.')

    info['guidance'] = guidance
    return jsonify(info), 200


def extract_topics(emotion_log):
    """Extract main topics from concerns"""
    topics = {}
    for entry in emotion_log:
        concerns = entry['emotions'].get('concerns', [])
        for concern in concerns:
            topics[concern] = topics.get(concern, 0) + 1
    
    # Sort by frequency
    sorted_topics = sorted(topics.items(), key=lambda x: x[1], reverse=True)
    return {topic: count for topic, count in sorted_topics[:10]}


if __name__ == '__main__':
    app.run(debug=True, port=5000)
