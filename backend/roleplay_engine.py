from backend.models import (
    RoleplaySession, RoleplayRequest, RoleplayResponse, 
    ConversationMessage, Language, DifficultyLevel, ScenarioType
)
from backend.gemini_client import GeminiClient
import uuid
from datetime import datetime
from typing import Dict, Optional

class RoleplayEngine:
    def __init__(self):
        self.gemini_client = GeminiClient()
        self.active_sessions: Dict[str, RoleplaySession] = {}
    
    def start_session(self, request: RoleplayRequest) -> RoleplayResponse:
        """Start a new roleplay session"""
        session_id = str(uuid.uuid4())
        
        # Create new session
        session = RoleplaySession(
            session_id=session_id,
            language=request.language,
            difficulty=request.difficulty,
            scenario=request.scenario,
            conversation=[],
            is_active=True
        )
        
        # Generate initial AI response to start the roleplay
        ai_response = self.gemini_client.generate_roleplay_response(
            language=request.language.value,
            difficulty=request.difficulty.value,
            scenario=request.scenario.value,
            conversation_history=[],
            user_message=None  # No user message for initial greeting
        )
        
        # Add AI message to conversation
        ai_message = ConversationMessage(
            role="ai",
            content=ai_response,
            timestamp=datetime.now().isoformat()
        )
        session.conversation.append(ai_message)
        
        # Store session
        self.active_sessions[session_id] = session
        
        return RoleplayResponse(
            ai_response=ai_response,
            session_id=session_id
        )
    
    def continue_conversation(self, session_id: str, user_message: str) -> RoleplayResponse:
        """Continue an existing conversation"""
        if session_id not in self.active_sessions:
            raise ValueError("Session not found")
        
        session = self.active_sessions[session_id]
        
        if not session.is_active:
            raise ValueError("Session is not active")
        
        # Add user message to conversation
        user_msg = ConversationMessage(
            role="user",
            content=user_message,
            timestamp=datetime.now().isoformat()
        )
        session.conversation.append(user_msg)
        
        # Prepare conversation history for AI
        conversation_history = [
            {"role": msg.role, "content": msg.content} 
            for msg in session.conversation
        ]
        
        # Generate AI response
        ai_response = self.gemini_client.generate_roleplay_response(
            language=session.language.value,
            difficulty=session.difficulty.value,
            scenario=session.scenario.value,
            conversation_history=conversation_history,
            user_message=user_message
        )
        
        # Add AI message to conversation
        ai_msg = ConversationMessage(
            role="ai",
            content=ai_response,
            timestamp=datetime.now().isoformat()
        )
        session.conversation.append(ai_msg)
        
        # Generate feedback for user's message
        feedback = None
        if len(session.conversation) > 2:  # Only provide feedback after some conversation
            feedback = self.gemini_client.provide_feedback(
                language=session.language.value,
                user_message=user_message,
                ai_response=ai_response
            )
        
        return RoleplayResponse(
            ai_response=ai_response,
            feedback=feedback,
            session_id=session_id
        )
    
    def get_session(self, session_id: str) -> Optional[RoleplaySession]:
        """Get session details"""
        return self.active_sessions.get(session_id)
    
    def end_session(self, session_id: str) -> bool:
        """End a roleplay session"""
        if session_id in self.active_sessions:
            self.active_sessions[session_id].is_active = False
            return True
        return False
    
    def get_conversation_history(self, session_id: str) -> list:
        """Get conversation history for a session"""
        if session_id in self.active_sessions:
            return [
                {
                    "role": msg.role,
                    "content": msg.content,
                    "timestamp": msg.timestamp
                }
                for msg in self.active_sessions[session_id].conversation
            ]
        return []
