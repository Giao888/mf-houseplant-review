"""Houseplant's one-line review of its caretaker.

Writes the review to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The line is the plant's own performance review of its human: honest about
watering, light and neglect, with comic timing and a fresh observation.
"""
import os

ENTRY = (
    "Five stars for enthusiasm, one for follow-through: you water me like "
    "I'm a rumour and shift me like furniture — yet somehow, against all "
    "odds, I am still alive and judging you."
)


def main() -> None:
    # Gate: the entry must be 1-199 characters of non-whitespace text.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
