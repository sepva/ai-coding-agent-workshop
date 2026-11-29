import argparse

parser = argparse.ArgumentParser(description="Say hello.")
parser.add_argument("name", nargs="?", default="world")
args = parser.parse_args()
print(f"Hello, {args.name}!")
