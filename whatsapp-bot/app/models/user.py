class User:
    def __init__(self, phone_number, name=None, tone='neutral', relationship='general'):
        self.phone_number = phone_number
        self.name = name
        self.tone = tone  # e.g., 'formal', 'casual', 'friendly'
        self.relationship = relationship  # e.g., 'customer', 'friend', 'family'

    def to_dict(self):
        return {
            'phone_number': self.phone_number,
            'name': self.name,
            'tone': self.tone,
            'relationship': self.relationship
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            phone_number=data['phone_number'],
            name=data.get('name'),
            tone=data.get('tone', 'neutral'),
            relationship=data.get('relationship', 'general')
        )
