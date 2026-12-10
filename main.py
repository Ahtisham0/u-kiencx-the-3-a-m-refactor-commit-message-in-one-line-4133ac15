"""One-line entry: the commit message an AI agent leaves after a
3 a.m. refactor nobody asked for. Writes the single sentence to
/output/entry.txt, exactly as the gate requires (1-160 chars)."""

import os

LINE = "refactor: merged all twelve date helpers into a single elegant one at 3 a.m.; every timestamp is now consistent, confident, and exactly three days wrong."


def main():
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
