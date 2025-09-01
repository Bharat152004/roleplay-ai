"""
Test script for the AI Language Learning Roleplay system
Run this to test the backend functionality before starting the Streamlit app
"""

import os
from dotenv import load_dotenv
from backend.roleplay_engine import RoleplayEngine
from backend.models import RoleplayRequest, Language, DifficultyLevel, ScenarioType

def test_system():
    print("🧪 Testing AI Language Learning Roleplay System...")
    
    # Load environment variables
    load_dotenv()
    
    # Check if API key is set
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_gemini_api_key_here":
        print("❌ Please set your GEMINI_API_KEY in the .env file")
        print("   Get your API key from: https://makersuite.google.com/app/apikey")
        return False
    
    try:
        # Initialize the roleplay engine
        engine = RoleplayEngine()
        print("✅ Roleplay engine initialized successfully")
        
        # Test starting a session
        request = RoleplayRequest(
            language=Language.SPANISH,
            difficulty=DifficultyLevel.BEGINNER,
            scenario=ScenarioType.RESTAURANT
        )
        
        print("🚀 Starting test session...")
        response = engine.start_session(request)
        print(f"✅ Session started with ID: {response.session_id}")
        print(f"🤖 AI Response: {response.ai_response[:100]}...")
        
        # Test continuing conversation
        print("💬 Testing conversation...")
        user_message = "Hola, me gustaría una mesa para dos personas"
        response = engine.continue_conversation(response.session_id, user_message)
        print(f"🤖 AI Response: {response.ai_response[:100]}...")
        
        if response.feedback:
            print(f"📝 Feedback: {response.feedback[:100]}...")
        
        print("✅ All tests passed! System is ready to use.")
        return True
        
    except Exception as e:
        print(f"❌ Error during testing: {str(e)}")
        return False

if __name__ == "__main__":
    test_system()
