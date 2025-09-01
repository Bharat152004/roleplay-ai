import streamlit as st
import os
from datetime import datetime
from backend.roleplay_engine import RoleplayEngine
from backend.models import RoleplayRequest, Language, DifficultyLevel, ScenarioType
from config.scenarios import SCENARIO_DESCRIPTIONS, DIFFICULTY_TIPS, LANGUAGE_CULTURE_NOTES

# Page configuration
st.set_page_config(
    page_title="AI Language Learning Roleplay",
    page_icon="🗣️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'roleplay_engine' not in st.session_state:
    try:
        st.session_state.roleplay_engine = RoleplayEngine()
    except ValueError as e:
        st.error(f"❌ {str(e)}")
        st.error("Please set up your Gemini API key in the .env file")
        st.stop()

if 'current_session_id' not in st.session_state:
    st.session_state.current_session_id = None

if 'conversation_history' not in st.session_state:
    st.session_state.conversation_history = []

if 'session_config' not in st.session_state:
    st.session_state.session_config = None

# Header
st.title("🗣️ AI-Powered Language Learning Roleplay")
st.markdown("Practice real-world conversations with AI in different languages and scenarios!")

# Sidebar for session configuration
st.sidebar.header("🎯 Session Setup")

# Language selection
selected_language = st.sidebar.selectbox(
    "Choose Language",
    options=[lang.value for lang in Language],
    index=0,
    key="language_select"
)

# Difficulty selection
selected_difficulty = st.sidebar.selectbox(
    "Difficulty Level",
    options=[diff.value for diff in DifficultyLevel],
    index=0,
    key="difficulty_select"
)

# Scenario selection
selected_scenario = st.sidebar.selectbox(
    "Roleplay Scenario",
    options=[scenario.value for scenario in ScenarioType],
    format_func=lambda x: SCENARIO_DESCRIPTIONS[ScenarioType(x)]["title"],
    key="scenario_select"
)

# Display scenario information
if selected_scenario:
    scenario_info = SCENARIO_DESCRIPTIONS[ScenarioType(selected_scenario)]
    st.sidebar.markdown(f"**{scenario_info['title']}**")
    st.sidebar.markdown(scenario_info["description"])
    
    with st.sidebar.expander("💡 Example Phrases"):
        for phrase in scenario_info["example_phrases"]:
            st.markdown(f"• {phrase}")

# Display difficulty tips
if selected_difficulty:
    difficulty_info = DIFFICULTY_TIPS[DifficultyLevel(selected_difficulty)]
    with st.sidebar.expander(f"📚 {selected_difficulty} Tips"):
        st.markdown(f"**Goal:** {difficulty_info['goals']}")
        st.markdown("**Tips:**")
        for tip in difficulty_info["tips"]:
            st.markdown(f"• {tip}")

# Display cultural notes for selected language
if selected_language in [lang.value for lang in Language if lang.value in LANGUAGE_CULTURE_NOTES]:
    culture_notes = LANGUAGE_CULTURE_NOTES[Language(selected_language)]
    with st.sidebar.expander(f"🌍 {selected_language} Cultural Notes"):
        for context, note in culture_notes.items():
            st.markdown(f"**{context.title()}:** {note}")

# Start new session button
if st.sidebar.button("🚀 Start New Session", type="primary"):
    try:
        request = RoleplayRequest(
            language=Language(selected_language),
            difficulty=DifficultyLevel(selected_difficulty),
            scenario=ScenarioType(selected_scenario)
        )
        
        response = st.session_state.roleplay_engine.start_session(request)
        st.session_state.current_session_id = response.session_id
        st.session_state.conversation_history = [
            {"role": "ai", "content": response.ai_response, "timestamp": datetime.now()}
        ]
        st.session_state.session_config = {
            "language": selected_language,
            "difficulty": selected_difficulty,
            "scenario": selected_scenario
        }
        st.rerun()
    except Exception as e:
        st.sidebar.error(f"Error starting session: {str(e)}")

# End session button
if st.session_state.current_session_id and st.sidebar.button("🛑 End Session", type="secondary"):
    st.session_state.roleplay_engine.end_session(st.session_state.current_session_id)
    st.session_state.current_session_id = None
    st.session_state.conversation_history = []
    st.session_state.session_config = None
    st.rerun()

# Main conversation area
col1, col2 = st.columns([2, 1])

with col1:
    if st.session_state.current_session_id:
        st.header("💬 Conversation")
        
        # Display current session info
        if st.session_state.session_config:
            config = st.session_state.session_config
            st.info(f"🎯 **Current Session:** {config['language']} | {config['difficulty']} | {config['scenario']}")
        
        # Display conversation history
        conversation_container = st.container()
        
        with conversation_container:
            for i, message in enumerate(st.session_state.conversation_history):
                if message["role"] == "ai":
                    with st.chat_message("assistant", avatar="🤖"):
                        st.markdown(message["content"])
                else:
                    with st.chat_message("user", avatar="👤"):
                        st.markdown(message["content"])
        
        # User input
        user_message = st.chat_input("Type your response here...")
        
        if user_message:
            # Add user message to history
            st.session_state.conversation_history.append({
                "role": "user", 
                "content": user_message, 
                "timestamp": datetime.now()
            })
            
            try:
                # Get AI response
                response = st.session_state.roleplay_engine.continue_conversation(
                    st.session_state.current_session_id, 
                    user_message
                )
                
                # Add AI response to history
                st.session_state.conversation_history.append({
                    "role": "ai", 
                    "content": response.ai_response, 
                    "timestamp": datetime.now()
                })
                
                # Store feedback for sidebar display
                if response.feedback:
                    st.session_state.latest_feedback = response.feedback
                
                st.rerun()
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    else:
        st.header("👋 Welcome to AI Language Learning!")
        st.markdown("""
        ### How it works:
        1. **Choose your language** from the sidebar
        2. **Select difficulty level** (Beginner, Intermediate, Advanced)
        3. **Pick a scenario** (Restaurant, Hotel, Shopping, etc.)
        4. **Start a new session** and begin practicing!
        
        ### Features:
        - 🤖 **AI Conversation Partner** - Practice with Gemini AI
        - 🎭 **Multiple Scenarios** - Real-world situations
        - 📈 **Difficulty Levels** - Tailored to your skill level
        - 💬 **Real-time Feedback** - Get corrections and tips
        - 🌍 **8 Languages** - Spanish, French, German, and more!
        
        ### Getting Started:
        Make sure you have set up your Gemini API key in the `.env` file. Then choose your preferences in the sidebar and click "Start New Session"!
        """)

# Feedback and tips sidebar
with col2:
    if st.session_state.current_session_id:
        st.header("📝 Learning Assistant")
        
        # Display latest feedback
        if hasattr(st.session_state, 'latest_feedback') and st.session_state.latest_feedback:
            st.subheader("💡 Feedback")
            st.markdown(st.session_state.latest_feedback)
        
        # Session stats
        st.subheader("📊 Session Stats")
        total_messages = len(st.session_state.conversation_history)
        user_messages = len([msg for msg in st.session_state.conversation_history if msg["role"] == "user"])
        
        st.metric("Total Messages", total_messages)
        st.metric("Your Messages", user_messages)
        
        # Quick phrases helper
        if st.session_state.session_config:
            scenario_key = ScenarioType(st.session_state.session_config['scenario'])
            st.subheader("🔤 Quick Phrases")
            scenario_info = SCENARIO_DESCRIPTIONS[scenario_key]
            for phrase in scenario_info["example_phrases"]:
                if st.button(f"💭 {phrase}", key=f"phrase_{phrase}"):
                    st.session_state.suggested_phrase = phrase
    
    else:
        st.header("🎯 Learning Tips")
        st.markdown("""
        ### Before You Start:
        - 🎧 Find a quiet environment
        - 📝 Keep notes of new vocabulary
        - 🗣️ Try speaking aloud
        - 💪 Don't be afraid of mistakes!
        
        ### Best Practices:
        - Start with beginner level
        - Focus on one scenario at a time
        - Practice regularly
        - Review feedback carefully
        """)

# Footer
st.markdown("---")
st.markdown("Made with ❤️ using Streamlit and Google Gemini AI | 🚀 Ready to learn a new language?")
