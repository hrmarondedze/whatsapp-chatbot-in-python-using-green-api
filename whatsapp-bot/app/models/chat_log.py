from datetime import datetime

class ChatLog:
    def __init__(self, phone_number, message, direction, timestamp=None):
        self.phone_number = phone_number
        self.message = message
        self.direction = direction  # 'incoming' or 'outgoing'
        self.timestamp = timestamp or datetime.now()

    def to_dict(self):
        return {
            'phone_number': self.phone_number,
            'message': self.message,
            'direction': self.direction,
            'timestamp': self.timestamp.isoformat()
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            phone_number=data['phone_number'],
            message=data['message'],
            direction=data['direction'],
            timestamp=datetime.fromisoformat(data['timestamp'])
        )
