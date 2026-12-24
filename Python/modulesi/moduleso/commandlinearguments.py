# demo.py
import sys

print("All:", sys.argv)
print("Script:", sys.argv[0])
print("Arguments:", sys.argv[1:])

# greet.py
import argparse

parser = argparse.ArgumentParser(description="Greet someone.")
parser.add_argument("name", help="person to greet")               # positional, required
parser.add_argument("-t", "--times", type=int, default=1,
                    help="number of greetings (default: %(default)s)")
parser.add_argument("-s", "--shout", action="store_true",
                    help="print in capitals")                     # flag

args = parser.parse_args()

message = f"Hello, {args.name}!"
if args.shout:
    message = message.upper()

for _ in range(args.times):
    print(message)
