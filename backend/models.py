from pydantic import BaseModel
from typing import List, Optional
from enum import Enum

class Language(str, Enum):
    SPANISH = "Spanish"
    FRENCH = "French"
    GERMAN = "German"
    ITALIAN = "Italian"
    PORTUGUESE = "Portuguese"
    JAPANESE = "Japanese"
    KOREAN = "Korean"
    MANDARIN = "Mandarin"

class DifficultyLevel(str, Enum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"

class ScenarioType(str, Enum):
    RESTAURANT = "Restaurant"
    HOTEL = "Hotel"
    JOB_INTERVIEW = "Job Interview"
    SHOPPING = "Shopping"
    TRAVEL = "Travel"
    BUSINESS_MEETING = "Business Meeting"
    CASUAL_CONVERSATION = "Casual Conversation"
    MEDICAL_APPOINTMENT = "Medical Appointment"

class ConversationMessage(BaseModel):
    role: str  # 'user' or 'ai'
    content: str
    timestamp: Optional[str] = None

class RoleplaySession(BaseModel):
    session_id: str
    language: Language
    difficulty: DifficultyLevel
    scenario: ScenarioType
    conversation: List[ConversationMessage] = []
    is_active: bool = True

class RoleplayRequest(BaseModel):
    language: Language
    difficulty: DifficultyLevel
    scenario: ScenarioType
    user_message: Optional[str] = None

class RoleplayResponse(BaseModel):
    ai_response: str
    feedback: Optional[str] = None
    corrections: Optional[List[str]] = None
    session_id: str
