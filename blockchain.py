from block import Block
from mempool import Mempool
from transaction import Transaction

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.mempool = Mempool()

    def create_genesis_block(self):
        return Block("Genesis Block", "0"*64, [])

    # remove this method
    def add_block(self, new_block, target_difficulty=2):
        new_block.previous_hash = self.chain[-1].hash
        new_block.mine_block(target_difficulty)
        self.chain.append(new_block)
    
    def add_transaction(self, sender, receiver, amount):
        transaction = Transaction(sender, receiver, amount)
        self.mempool.add_transaction(transaction)

    # remove this method
    def get_lastest_block(self):
        return self.chain[-1]
    
    def mine_block(self, miner_address, target_difficulty=5):
        reward_tx = Transaction("Network", miner_address, 50)

        txs = [reward_tx] + self.mempool.get_transactions()

        new_block = Block(
            "Some Block Data",
            self.chain[-1].hash,
            txs)
        
        print("Mining new block with transactions:")
        new_block.mine_block(target_difficulty)
        self.chain.append(new_block)
        print("Block added to the blockchain.")
