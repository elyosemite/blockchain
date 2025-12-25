from block import Block
from blockchain import Blockchain


class AddBlock:
    def handle(self, blockchain: Blockchain, data, target_difficulty=2):
        new_block = Block(data, blockchain.get_lastest_block().hash if blockchain.chain else "")
        blockchain.add_block(new_block, target_difficulty)
        print("Block added to the blockchain:")
        print(new_block)
