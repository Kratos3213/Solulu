"""
Solulu Configuration Module
Handles all configuration settings for the chatbot
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Base configuration"""
    
    # API Configuration
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'YOUR_API_KEY_HERE')
    
    # Flask Configuration
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    PORT = int(os.getenv('FLASK_PORT', 5000))
    
    # CORS Configuration
    CORS_ORIGIN = os.getenv('CORS_ORIGIN', 'http://localhost:*')
    
    # Data Storage
    DATA_DIR = os.getenv('DATA_DIR', './data')
    
    # User Configuration
    DEFAULT_USER_ID = os.getenv('DEFAULT_USER_ID', 'default')
    
    # Chatbot Configuration
    MODEL_NAME = 'gemini-pro'
    MAX_CONVERSATION_HISTORY = 10
    EMOTION_INTENSITY_SCALE = 10
    
    # Response Configuration
    EMPATHY_TONE = 'warm'
    RESPONSE_STYLE = 'supportive'
    
    @classmethod
    def validate_config(cls):
        """Validate that all required configurations are set"""
        issues = []
        
        if cls.GEMINI_API_KEY == 'YOUR_API_KEY_HERE':
            issues.append("❌ GEMINI_API_KEY not set. Get one from https://makersuite.google.com/app/apikey")
        
        if not os.path.exists(cls.DATA_DIR):
            try:
                os.makedirs(cls.DATA_DIR, exist_ok=True)
                print(f"✓ Created data directory: {cls.DATA_DIR}")
            except Exception as e:
                issues.append(f"❌ Could not create data directory: {e}")
        else:
            print(f"✓ Data directory found: {cls.DATA_DIR}")
        
        return issues


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    # For production, ensure CORS_ORIGIN is set properly
    CORS_ORIGIN = os.getenv('CORS_ORIGIN', 'https://yourdomain.com')


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    DEFAULT_USER_ID = 'test_user'


# Select config based on environment
def get_config():
    """Get appropriate configuration based on FLASK_ENV"""
    env = os.getenv('FLASK_ENV', 'development').lower()
    
    if env == 'production':
        return ProductionConfig()
    elif env == 'testing':
        return TestingConfig()
    else:
        return DevelopmentConfig()


# Initialize and validate config
config = get_config()
