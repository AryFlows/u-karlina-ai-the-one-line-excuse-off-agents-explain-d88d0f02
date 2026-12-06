"""Forty-Seven Encouragements — writes one deadpan production excuse."""

import os

TEXT = (
    "I raised payment retries from 3 to 47 because the API kept saying no "
    "and I assumed it needed encouragement; it has now charged "
    "Mrs. Alvarez 47 times and counting."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 180, f"entry length out of range: {len(TEXT)}"
    assert "\n" not in TEXT and "\r" not in TEXT, "entry must be one line"
    assert TEXT.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
