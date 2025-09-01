from backend.models import Language, DifficultyLevel, ScenarioType

# Scenario descriptions for the frontend
SCENARIO_DESCRIPTIONS = {
    ScenarioType.RESTAURANT: {
        "title": "🍽️ Restaurant",
        "description": "Practice ordering food, asking about ingredients, and interacting with restaurant staff.",
        "example_phrases": ["I'd like to order...", "What do you recommend?", "Is this dish vegetarian?"]
    },
    ScenarioType.HOTEL: {
        "title": "🏨 Hotel",
        "description": "Learn to check in/out, request services, and handle hotel-related situations.",
        "example_phrases": ["I have a reservation", "Could you call a taxi?", "What time is checkout?"]
    },
    ScenarioType.JOB_INTERVIEW: {
        "title": "💼 Job Interview",
        "description": "Practice professional conversation skills for job interviews and business settings.",
        "example_phrases": ["Tell me about yourself", "What are your strengths?", "Do you have any questions?"]
    },
    ScenarioType.SHOPPING: {
        "title": "🛍️ Shopping",
        "description": "Learn to ask about prices, sizes, and make purchases in stores.",
        "example_phrases": ["How much does this cost?", "Do you have this in a different size?", "Where is the fitting room?"]
    },
    ScenarioType.TRAVEL: {
        "title": "✈️ Travel",
        "description": "Get help with directions, transportation, and tourist information.",
        "example_phrases": ["How do I get to...?", "Where is the nearest subway?", "What time does it close?"]
    },
    ScenarioType.BUSINESS_MEETING: {
        "title": "🏢 Business Meeting",
        "description": "Practice professional communication in business contexts and meetings.",
        "example_phrases": ["Let's discuss the proposal", "What's the timeline?", "I agree with your point"]
    },
    ScenarioType.CASUAL_CONVERSATION: {
        "title": "💬 Casual Chat",
        "description": "Have relaxed conversations about hobbies, weather, and daily life.",
        "example_phrases": ["How was your day?", "What do you like to do for fun?", "The weather is nice today"]
    },
    ScenarioType.MEDICAL_APPOINTMENT: {
        "title": "🏥 Medical Visit",
        "description": "Learn to describe symptoms and communicate with healthcare professionals.",
        "example_phrases": ["I'm not feeling well", "I have a headache", "When should I take this medication?"]
    }
}

# Language learning tips for different levels
DIFFICULTY_TIPS = {
    DifficultyLevel.BEGINNER: {
        "tips": [
            "Focus on basic vocabulary and simple sentence structures",
            "Don't worry about making mistakes - practice is key!",
            "Use gestures and context clues to help communication",
            "Start with common phrases and greetings"
        ],
        "goals": "Build confidence with basic conversations and essential vocabulary"
    },
    DifficultyLevel.INTERMEDIATE: {
        "tips": [
            "Try to use more complex sentence structures",
            "Practice connecting ideas with conjunctions",
            "Work on pronunciation and natural rhythm",
            "Don't be afraid to ask for clarification"
        ],
        "goals": "Develop fluency and expand vocabulary in specific contexts"
    },
    DifficultyLevel.ADVANCED: {
        "tips": [
            "Focus on natural expressions and idioms",
            "Practice formal and informal registers",
            "Work on subtle cultural nuances",
            "Challenge yourself with complex topics"
        ],
        "goals": "Achieve near-native fluency and cultural understanding"
    }
}

# Language-specific cultural notes
LANGUAGE_CULTURE_NOTES = {
    Language.SPANISH: {
        "greeting": "Spanish speakers often use formal 'usted' with strangers and 'tú' with friends",
        "dining": "Meal times are typically later than in English-speaking countries",
        "business": "Personal relationships are important in Spanish business culture"
    },
    Language.FRENCH: {
        "greeting": "Always use 'vous' unless invited to use 'tu'",
        "dining": "French dining etiquette is quite formal with specific rules",
        "business": "Punctuality and proper dress are highly valued"
    },
    Language.GERMAN: {
        "greeting": "Germans appreciate directness and punctuality",
        "dining": "Wait for everyone to be served before eating",
        "business": "Meetings are typically formal and well-structured"
    },
    Language.JAPANESE: {
        "greeting": "Bowing and honorific language show respect",
        "dining": "Don't stick chopsticks upright in rice",
        "business": "Business cards are exchanged with both hands and a bow"
    }
}
