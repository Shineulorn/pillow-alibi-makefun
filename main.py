"""Entry program for the make.fun bounty "The Pillow's Alibi: One Funny Line".

Writes the entry line to /output/entry.txt as a single UTF-8 line.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The entry line. Bounty requirements: one English sentence, first person
# as a pillow, at most 20 words and 160 characters.
ENTRY = "I was busy supporting their head and sabotaging their career."


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
