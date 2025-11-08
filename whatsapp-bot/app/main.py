from flask import Flask, request, jsonify
import os
from dotenv import load_dotenv
from app.handlers.message_handler import MessageHandler
from app.utils.logger import setup_logger

# Load environment variables
load_dotenv()

app = Flask(__name__)
logger = setup_logger()

# Initialize MessageHandler with Green-API credentials
GREEN_API_URL = os.getenv('GREEN_API_URL', 'https://api.green-api.com')
GREEN_API_TOKEN = os.getenv('GREEN_API_TOKEN')
if not GREEN_API_TOKEN:
    logger.error("GREEN_API_TOKEN not found in environment variables")
    # For testing, use a placeholder instead of exiting
    GREEN_API_TOKEN = 'placeholder_token'

message_handler = MessageHandler(GREEN_API_URL, GREEN_API_TOKEN)

@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        data = request.get_json()
        logger.info(f"Received webhook data: {data}")

        # Check if it's a message
        if 'typeWebhook' in data and data['typeWebhook'] == 'incomingMessageReceived':
            message_handler.handle_incoming_message(data)

        return jsonify({'status': 'ok'}), 200

    except Exception as e:
        logger.error(f"Error processing webhook: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    logger.info(f"Starting WhatsApp Bot on port {port}")
    app.run(host='0.0.0.0', port=port, debug=True)
