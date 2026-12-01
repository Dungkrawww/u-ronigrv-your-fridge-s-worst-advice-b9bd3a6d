#!/usr/bin/env python3
"""Your Fridge's Worst Advice — one line of terrible advice from a smart fridge.

The program writes the entry to /output/entry.txt (the gate checks UTF-8 text
of 1 to 280 characters) and prints it.
"""

import os

ENTRY = "Don't answer the door — tell them you moved out. I've been handling the mailman for months, and he already thinks I'm the homeowner."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
