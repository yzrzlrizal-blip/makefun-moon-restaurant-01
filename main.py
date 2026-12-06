"""One-Sentence Moon Restaurant Review.

Reads the single review sentence from review.txt, validates it against
the competition gate (UTF-8, one line, 1-240 characters, not only
whitespace), and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. Deterministic: no network, no clock, no randomness.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REVIEW_FILE = HERE / "review.txt"

MIN_CHARS = 1
MAX_CHARS = 240


def load_review() -> str:
    """Read review.txt as UTF-8 and return its single sentence."""
    raw = REVIEW_FILE.read_bytes()
    text = raw.decode("utf-8")  # raises UnicodeDecodeError on bad UTF-8
    lines = text.splitlines()
    if len(lines) != 1:
        raise ValueError(
            f"review.txt must hold exactly one line, found {len(lines)}"
        )
    sentence = lines[0]
    if sentence != sentence.strip():
        raise ValueError("review must not start or end with whitespace")
    if not MIN_CHARS <= len(sentence) <= MAX_CHARS:
        raise ValueError(
            f"review must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"found {len(sentence)}"
        )
    if not sentence.strip():
        raise ValueError("review must not be only whitespace")
    if any(ord(ch) < 32 for ch in sentence):
        raise ValueError("review must not contain control characters")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("review must be exactly one sentence ending in '.'")
    return sentence


def main() -> int:
    sentence = load_review()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    payload = (sentence + "\n").encode("utf-8")
    entry_path.write_bytes(payload)
    # Read back and verify the bytes match what was written.
    if entry_path.read_bytes() != payload:
        raise RuntimeError("entry.txt read-back mismatch")
    print(f"wrote {len(payload)} bytes to {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
