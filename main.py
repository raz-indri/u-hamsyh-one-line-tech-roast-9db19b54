"""One-Line Tech Roast entry.

The joke's turn: autocomplete promises to help you write, but here it
finishes your sentence before you even know what you were lying about —
the tool knows your lie before you do.
"""

import os

LINE = "Autocomplete finished my sentence before I knew what I was lying about."


def main() -> None:
    # Gate: exactly one line, 1-160 chars, UTF-8, not only whitespace.
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} out of range"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
