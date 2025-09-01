import google.generativeai as genai
import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

class GeminiClient:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    def generate_response(self, prompt: str) -> str:
        """Generate a response using Gemini API"""
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def generate_roleplay_response(
        self, 
        language: str,
        difficulty: str,
        scenario: str,
        conversation_history: list,
        user_message: Optional[str] = None
    ) -> str:
        """Generate a roleplay response with context"""
        
        # Build conversation context
        context = ""
        for msg in conversation_history[-5:]:  # Last 5 messages for context
            context += f"{msg['role'].capitalize()}: {msg['content']}\n"
        
        prompt = self._build_roleplay_prompt(
            language, difficulty, scenario, context, user_message
        )
        
        return self.generate_response(prompt)
    
    def provide_feedback(
        self, 
        language: str,
        user_message: str,
        ai_response: str
    ) -> str:
        """Provide feedback on user's language usage"""
        
        prompt = f"""
        You are a language learning assistant. Analyze the following user message in {language} and provide constructive feedback.
        
        User message: "{user_message}"
        
        Please provide:
        1. Grammar corrections (if any)
        2. Vocabulary suggestions for improvement
        3. Cultural context notes (if relevant)
        4. Encouragement and positive reinforcement
        
        Keep the feedback encouraging and constructive. Focus on 2-3 key points maximum.
        Format your response as clear, actionable feedback.
        """
        
        return self.generate_response(prompt)
    
    def _build_roleplay_prompt(
        self, 
        language: str,
        difficulty: str,
        scenario: str,
        context: str,
        user_message: Optional[str]
    ) -> str:
        """Build the roleplay prompt for Gemini"""
        
        difficulty_instructions = {
            "Beginner": "Use simple vocabulary, short sentences, and basic grammar. Speak slowly and clearly.",
            "Intermediate": "Use moderate vocabulary and sentence complexity. Include some idiomatic expressions.",
            "Advanced": "Use sophisticated vocabulary, complex sentences, and natural speech patterns."
        }
        
        scenario_contexts = {
            "Restaurant": "You are a waiter/waitress in a restaurant. Help the customer order food, explain the menu, and provide recommendations.",
            "Hotel": "You are a hotel receptionist. Help with check-in/check-out, room service, and hotel amenities.",
            "Job Interview": "You are an interviewer conducting a job interview. Ask relevant questions about experience and skills.",
            "Shopping": "You are a shop assistant helping a customer find and purchase items.",
            "Travel": "You are a travel guide or local person helping a tourist with directions and recommendations.",
            "Business Meeting": "You are a business professional in a meeting discussing projects and strategies.",
            "Casual Conversation": "You are a friendly local person having a casual chat about daily life and interests.",
            "Medical Appointment": "You are a doctor or nurse helping a patient describe symptoms and providing advice."
        }
        
        prompt = f"""
        You are an AI language learning partner. You are having a roleplay conversation in {language}.
        
        SCENARIO: {scenario_contexts.get(scenario, scenario)}
        DIFFICULTY LEVEL: {difficulty} - {difficulty_instructions.get(difficulty, '')}
        LANGUAGE: {language}
        
        CONVERSATION CONTEXT:
        {context}
        
        INSTRUCTIONS:
        1. Respond ONLY in {language} (except for this instruction)
        2. Stay in character for the {scenario} scenario
        3. Adapt your language complexity to the {difficulty} level
        4. Be encouraging and patient
        5. Keep responses concise but natural (2-3 sentences max)
        6. If the user makes mistakes, gently incorporate corrections in your natural response
        
        """
        
        if user_message:
            prompt += f"\nUser just said: '{user_message}'\n\nRespond naturally in character:"
        else:
            prompt += f"\nStart the {scenario} roleplay scenario. Greet the user and set the scene:"
        
        return prompt
