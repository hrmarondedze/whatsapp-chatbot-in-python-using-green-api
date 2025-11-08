from app.utils.logger import setup_logger

logger = setup_logger()

class ToneRules:
    def __init__(self):
        self.tone_adjustments = {
            'formal': {
                'slang': {'lol': 'I find that amusing', 'brb': 'I will return shortly', 'omg': 'I am surprised'},
                'casual_phrases': {'hey': 'Hello', 'sup': 'How are you', 'wanna': 'would like to'}
            },
            'casual': {
                'formal': {'Hello': 'Hey', 'I am': "I'm", 'do not': "don't", 'cannot': "can't"}
            },
            'friendly': {
                'neutral': {'Hello': 'Hi there!', 'Thank you': 'Thanks a lot!', 'Please': 'Could you'}
            }
        }

    def apply_rules(self, message, user):
        tone = user.tone
        if tone not in self.tone_adjustments:
            return message

        adjusted_message = message
        adjustments = self.tone_adjustments[tone]

        for category, rules in adjustments.items():
            for old, new in rules.items():
                adjusted_message = adjusted_message.replace(old, new)

        if adjusted_message != message:
            logger.info(f"Applied {tone} tone rules to message from {user.phone_number}")

        return adjusted_message
