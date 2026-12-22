"""One Line: The Funniest Excuse for Wearing Pajamas All Day.

Writes a single English line (<=200 chars) to /output/entry.txt.
"""
import os

# v1 draft: declining the meeting.
LINE = "I've worn these pajamas all day because changing felt like a meeting I could decline."

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
