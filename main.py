"""One Line: The Funniest Excuse for Wearing Pajamas All Day.

Writes a single English line (<=200 chars) to /output/entry.txt.
"""
import os

# v3 (final): day count, dead elastic, toothpaste constellation, couch loyalty.
LINE = (
    "It's day 214 in these pajamas — the elastic quit in June, there's a "
    "toothpaste constellation on the chest, and changing now would feel "
    "like cheating on the couch."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
