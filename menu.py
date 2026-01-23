class Menu:
    def __init__(self, blockchain):
        self.blockchain = blockchain

    def display(self):
        print("\n" + "="*40)
        print("Welcome to the Blockchain Menu")
        print("="*40)
        print("1. Add a transaction")
        print("2. View Blockchain")
        print("3. Look at mempool")
        print("4. Mine the new block")
        print("5. Exit")
        print("="*40)

    def get_user_choice(self):
        choice = input("Please enter your choice (1-5): ")
        return choice

    def handle_choice(self, choice):
        if choice == '1':
            sender = input("Enter sender address: ")
            receiver = input("Enter receiver address: ")
            amount = float(input("Enter amount: "))
            self.blockchain.add_transaction(sender, receiver, amount)
            print("Transaction has been added to the mempool.")
        elif choice == '2':
            print("\nCurrent Blockchain:")
            for i, block in enumerate(self.blockchain.chain):
                print(f"\n--- Block #{i} ---")
                print(block)
        elif choice == '3':
            target_difficulty = int(input("Enter mining difficulty (number of leading zeros): "))
            last_block = self.blockchain.chain[-1]
            last_block.mine_block(target_difficulty)
        elif choice == '4':
            print("Exiting the menu. Goodbye!")
            return False
        else:
            print("Invalid choice. Please try again.")
        return True

    def run(self):
        """Run the menu loop until user chooses to exit."""
        running = True
        while running:
            self.display()
            choice = self.get_user_choice()
            running = self.handle_choice(choice)
