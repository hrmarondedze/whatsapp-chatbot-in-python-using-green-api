import requests
from app.utils.logger import setup_logger
from app.utils.db import Database
from app.models.chat_log import ChatLog
from app.models.user import User
from app.handlers.response_engine import ResponseEngine
from app.handlers.tone_rules import ToneRules

logger = setup_logger()
db = Database()

class MessageHandler:
    def __init__(self, green_api_url, green_api_token):
        self.green_api_url = green_api_url
        self.green_api_token = green_api_token
        self.response_engine = ResponseEngine()
        self.tone_rules = ToneRules()

    def handle_incoming_message(self, data):
        try:
            message_data = data.get('messageData', {})
            text_message = message_data.get('textMessageData', {}).get('textMessage', '')
            sender = data.get('senderData', {}).get('sender', '')

            if not text_message or not sender:
                logger.warning("Invalid message data received")
                return

            # Log incoming message
            chat_log = ChatLog(sender, text_message, 'incoming')
            db.save_chat_log(chat_log)

            # Get or create user
            user = db.get_user(sender)
            if not user:
                user = User(sender)
                db.save_user(user)

            # Apply tone rules
            adjusted_message = self.tone_rules.apply_rules(text_message, user)

            # Generate response
            response = self.response_engine.generate_response(adjusted_message, user)

            # Send response
            self.send_message(sender, response)

            # Log outgoing message
            response_log = ChatLog(sender, response, 'outgoing')
            db.save_chat_log(response_log)

            logger.info(f"Handled message from {sender}: {text_message} -> {response}")

        except Exception as e:
            logger.error(f"Error handling incoming message: {str(e)}")

    def send_message(self, recipient, message):
        url = f"{self.green_api_url}/waInstance{self.green_api_token}/sendMessage/{self.green_api_token}"
        payload = {
            "chatId": f"{recipient}@c.us",
            "message": message
        }
        headers = {'Content-Type': 'application/json'}

        response = requests.post(url, json=payload, headers=headers)
        if response.status_code == 200:
            logger.info(f"Message sent to {recipient}")
        else:
            logger.error(f"Failed to send message to {recipient}: {response.text}")
