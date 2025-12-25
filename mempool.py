class Mempool:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        """Add a new transaction to the mempool."""
        self.transactions.append(transaction)

    def get_transactions(self, limit=5):
        """Return a list of all transactions in the mempool."""
        selected_transactions = self.transactions[:limit]
        self.transactions = self.transactions[limit:]
        return selected_transactions