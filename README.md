# Blockchain CLI

A simple command-line blockchain implementation in Python with transaction management, proof-of-work mining, and mempool support.

## Features

- **Transaction Management** – Add transactions with sender, receiver, and amount
- **Blockchain** – Maintains a chain of blocks with cryptographic hashing
- **Mempool** – Temporarily stores pending transactions before mining
- **Proof-of-Work Mining** – Mine blocks with adjustable difficulty levels
- **Block Explorer** – View the entire blockchain structure

## Project Structure

```
blockchain/
├── block.py              # Block class with hash calculation and mining
├── blockchain.py         # Main blockchain implementation
├── transaction.py        # Transaction class
├── mempool.py           # Mempool for pending transactions
├── proof_of_work.py     # Proof-of-work algorithms
├── menu.py              # CLI menu interface
└── menu2/               # Additional menu modules
    └── add_block.py
```

## How to Run

1. **Start the CLI**:
   ```bash
   python menu.py
   ```

2. **Follow the interactive menu** to manage your blockchain

## Menu Options

The blockchain CLI provides the following options:

### **1. Add a Transaction**
Add a new transaction to the mempool.
- **Input**: Sender address, receiver address, and amount
- **Output**: Confirmation that the transaction was added

### **2. View Blockchain**
Display the entire blockchain with all blocks and their details.
- **Output**: Shows each block with:
  - Block number
  - Data
  - Previous hash
  - Transactions list
  - Timestamp
  - Nonce
  - Block hash

### **3. Look at Mempool**
View pending transactions waiting to be mined.
- **Output**: List of transactions in the mempool

### **4. Mine the New Block**
Mine a new block with transactions from the mempool.
- **Input**: Mining difficulty (number of leading zeros in hash)
- **Process**: 
  - Creates a reward transaction (50 coins to miner)
  - Adds pending transactions from mempool
  - Solves proof-of-work puzzle
  - Adds block to blockchain
- **Output**: Confirmation that the block was mined and added

### **5. Exit**
Exit the blockchain CLI.

## Components

### Block (`block.py`)
- Stores data, transactions, timestamp, and nonce
- Calculates SHA-256 hash of block contents
- Implements proof-of-work mining with configurable difficulty

### Transaction (`transaction.py`)
- Represents a transaction between sender and receiver
- Includes amount and timestamp

### Mempool (`mempool.py`)
- Queue of unconfirmed transactions
- Methods to add and retrieve transactions (limited to 5 per block by default)

### Blockchain (`blockchain.py`)
- Maintains chain of blocks starting with genesis block
- Manages transaction addition to mempool
- Handles block mining and addition to chain

## CLI Usage Example

### Starting the Program

```bash
$ python menu.py

========================================
Welcome to the Blockchain Menu
========================================
1. Add a transaction
2. View Blockchain
3. Look at mempool
4. Mine the new block
5. Exit
========================================
Please enter your choice (1-5):
```

### Step-by-Step Example

#### **Step 1: Add First Transaction**

```
Please enter your choice (1-5): 1
Enter sender address: Alice
Enter receiver address: Bob
Enter amount: 10
Transaction added to the mempool.

========================================
Welcome to the Blockchain Menu
========================================
1. Add a transaction
2. View Blockchain
3. Look at mempool
4. Mine the new block
5. Exit
========================================
Please enter your choice (1-5):
```

#### **Step 2: Add Second Transaction**

```
Please enter your choice (1-5): 1
Enter sender address: Bob
Enter receiver address: Charlie
Enter amount: 5
Transaction added to the mempool.
```

#### **Step 3: View Mempool**

```
Please enter your choice (1-5): 3
Enter mining difficulty (number of leading zeros): 2

Mining new block with transactions:
Block mining in progress...
Block added to the blockchain.
```

#### **Step 4: View the Blockchain**

```
Please enter your choice (1-5): 2

Current Blockchain:

--- Block #0 ---
	Data: Genesis Block
	Previous Hash: 0000000000000000000000000000000000000000000000000000000000000000
	Transactions: []
	Timestamp: 2025-12-25 10:30:45.123456
	Nonce: 100
	Hash: 00a1f2c3d4e5f6g7h8i9j0k1l2m3n4o5

--- Block #1 ---
	Data: Some Block Data
	Previous Hash: 00a1f2c3d4e5f6g7h8i9j0k1l2m3n4o5
	Transactions: [Network -> Alice: 50 at 2025-12-25 10:31:00.456789, Alice -> Bob: 10 at 2025-12-25 10:30:50.234567, Bob -> Charlie: 5 at 2025-12-25 10:31:05.567890]
	Timestamp: 2025-12-25 10:31:10.654321
	Nonce: 456
	Hash: 00b2e3f4g5h6i7j8k9l0m1n2o3p4q5r6
```

#### **Step 5: Exit**

```
Please enter your choice (1-5): 5
Exiting the menu. Goodbye!
```

## Example Workflow

1. **Start the program** – `python menu.py`
2. **Add multiple transactions** – Use Option 1 repeatedly (e.g., Alice → Bob, Bob → Charlie)
3. **Check the mempool** – Use Option 3 before mining
4. **Mine a new block** – Use Option 4 with a difficulty level (e.g., 2 or 3)
5. **View the blockchain** – Use Option 2 to see all blocks with transactions
6. **Repeat or exit** – Add more transactions and mine more blocks, or use Option 5 to exit

## Mining Difficulty

The difficulty parameter determines how many leading zeros the block hash must have:
- **Difficulty 2**: ~4 iterations (fast)
- **Difficulty 3**: ~16 iterations
- **Difficulty 4**: ~256 iterations
- **Difficulty 5+**: Exponentially slower (for demonstration)

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## License

This is an educational blockchain implementation.
