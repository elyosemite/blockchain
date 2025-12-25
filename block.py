import datetime
import hashlib
import time

class Block:
    def __init__(self, data, previous_hash, transactions, nonce = 0):
        self.data = data
        self.previous_hash = previous_hash
        self.transactions = transactions
        self.timestamp = datetime.datetime.now()
        self.nonce = nonce
        self.hash = self.calculate_hash()

    def __str__(self):
        return (
            f"\tData: {self.data}\n"
            f"\tPrevious Hash: {self.previous_hash}\n"
            f"\tTransactions: {self.transactions}\n"
            f"\tTimestamp: {self.timestamp}\n"
            f"\tNonce: {self.nonce}\n"
            f"\tHash: {self.hash}"
        )

    def calculate_hash(self):
        sha256 = hashlib.sha256()
        sha256.update((str(self.data) +
                    str(self.previous_hash) +
                    str(self.timestamp) +
                    str([str(tx) for tx in self.transactions]) +
                    str(self.nonce)).encode('utf-8'))
        return sha256.hexdigest()
    
    def mine_block(self, target_difficulty):
        start_time = time.time()
        while self.hash[:target_difficulty] != '0' * target_difficulty:
            self.nonce += 1
            self.hash = self.calculate_hash()
            # print(f"Mining... Current nonce: {self.nonce}, Hash: {self.hash}")
        elapsed_time = time.time() - start_time
        print(f"\n\n\tBlock mined:")
        print(self)
        print(f"\tTime elapsed: {elapsed_time:.4f} seconds\n\n")
