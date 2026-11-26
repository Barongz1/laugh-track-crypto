"""Laugh Track: The Crypto Trading Joke Contest — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The joke: every "buy the dip" ends with a bigger dip, and the portfolio becomes a museum of support levels that never held.
TEXT = "I bought the dip, then the dip bought a bigger dip, and now my portfolio is just a museum of every support level that never held."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
