#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one deadpan excuse, 1-180 characters, to /output/entry.txt.
"""
import os

EXCUSE = (
    "I flipped the feature flag at 03:12 because staging said it was safe. "
    "Staging has never met production."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
