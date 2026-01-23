from datetime import datetime

class Transaction:
    def __init__(self, sender, receiver, amount):
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.timestamp = datetime.now()
    def __repr__(self):
        return f"{self.sender} -> {self.receiver}: {self.amount} at {self.timestamp}"
