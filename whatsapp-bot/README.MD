# WhatsApp Chatbot with Green-API

An automated WhatsApp chatbot built with Python, Flask, and Green-API for handling personalized conversations, automated responses, and custom rule-based logic.

## Features

- WhatsApp integration via Green-API
- Message receiving, parsing, and intelligent response generation
- Configurable "tone and rules" per user (formal, casual, friendly)
- Scalable structure for future AI-based expansion (e.g., ChatGPT-like responses)
- SQLite database for user data and chat logs
- Comprehensive logging

## Project Structure

```
whatsapp-bot/
│
├── app/
│   ├── main.py                 # Flask app and webhook setup
│   ├── handlers/
│   │   ├── message_handler.py  # Processes incoming messages
│   │   ├── response_engine.py  # Generates responses
│   │   └── tone_rules.py       # Applies tone adjustments
│   ├── utils/
│   │   ├── db.py               # Database operations
│   │   └── logger.py           # Logging setup
│   └── models/
│       ├── user.py             # User data model
│       └── chat_log.py         # Chat log data model
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables
└── README.md                   # This file
```

## Setup

1. **Clone or download the project**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Green-API:**
   - Sign up for Green-API at https://green-api.com/
   - Get your API token and instance ID
   - Update `.env` file with your credentials:
     ```
     GREEN_API_TOKEN=your_actual_token_here
     ```

4. **Set up webhook:**
   - In Green-API dashboard, set the webhook URL to: `https://your-domain.com/webhook`
   - For local development, use ngrok or similar to expose your local server

5. **Run the bot:**
   ```bash
   python app/main.py
   ```

## Usage

- Send messages to your WhatsApp number connected to Green-API
- The bot will automatically respond based on message content and user tone settings
- User data and chat logs are stored in SQLite database

## Customization

- **Tone Rules:** Modify `tone_rules.py` to add new tone types or adjustment rules
- **Response Engine:** Enhance `response_engine.py` for more intelligent responses
- **User Management:** Update user tone/relationship in the database for personalized interactions

## Future Enhancements

- Integrate with AI models (ChatGPT, etc.) for more natural conversations
- Add sentiment analysis for emotion-aware responses
- Implement conversation context and memory
- Add multimedia message support

## License

This project is open-source. Feel free to modify and distribute.
