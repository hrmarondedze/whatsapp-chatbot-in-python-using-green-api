import random
from app.utils.logger import setup_logger

logger = setup_logger()

class ResponseEngine:
    def __init__(self):
        self.responses = {
            'greeting': [
                "Hello! How can I help you today?",
                "Hi there! What's on your mind?",
                "Greetings! How may I assist you?"
            ],
            'question': [
                "That's an interesting question. Let me think...",
                "Good question! Here's what I think:",
                "I'm here to help with that."
            ],
            'general': [
                "I understand. Let me assist you with that.",
                "Thanks for sharing that. Here's my response:",
                "Got it. Here's how I can help:"
            ],
            'farewell': [
                "Goodbye! Have a great day!",
                "Take care! See you soon.",
                "Farewell! Don't hesitate to reach out again."
            ]
        }

    def generate_response(self, message, user):
        # Simple keyword-based response generation
        message_lower = message.lower()

        if any(word in message_lower for word in ['hello', 'hi', 'hey']):
            response = random.choice(self.responses['greeting'])
        elif '?' in message:
            response = random.choice(self.responses['question'])
        elif any(word in message_lower for word in ['bye', 'goodbye', 'see you']):
            response = random.choice(self.responses['farewell'])
        else:
            response = random.choice(self.responses['general'])

        # Apply user-specific customization (placeholder for future AI integration)
        if user.relationship == 'customer':
            response = f"As a valued customer, {response}"
        elif user.relationship == 'friend':
            response = f"Hey buddy, {response}"

        logger.info(f"Generated response for {user.phone_number}: {response}")
        return response
