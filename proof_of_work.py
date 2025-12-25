import argparse

from blockchain import Blockchain
from menu import Menu

def parse_args():
	parser = argparse.ArgumentParser(description="Run proof of work for a block.")
	parser.add_argument(
		"difficulty",
		type=int,
		help="Number of leading zeros required in the block hash.",
	)
	return parser.parse_args()


def main():
	args = parse_args()
	if args.difficulty < 1:
		raise ValueError("Difficulty must be a positive integer.")

	blockchain = Blockchain()
	menu = Menu(blockchain)
	menu.run()

if __name__ == "__main__":
	main()