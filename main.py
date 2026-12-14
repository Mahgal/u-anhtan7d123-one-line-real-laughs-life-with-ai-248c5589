"""Entry program for u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.

Writes the one funny line about daily life with AI assistants to
entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
Deterministic, standard library only, no network.
"""
import hashlib
import os
import sys

# The joke: total recall everywhere except the one place it
# would actually help at midnight -- the open fridge. The last
# clause makes the human and
# the assistant equals in the same small failure.
# Revised once: "which makes two of us" replaced a flatter ending
# so the punchline is the partnership, not the fridge.
LINE = (
    "My AI assistant remembers everything except why I opened the "
    "fridge, which makes two of us."
)
LIMIT = 140


def entry_line() -> str:
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT, f"entry is {len(line)} chars, limit {LIMIT}"
    assert "\n" not in line, "entry must be one line"
    return line


def digest(line: str) -> str:
    return hashlib.sha256(line.encode("utf-8")).hexdigest()[:16]


def audit(line: str) -> dict:
    """Small deterministic audit of the entry's shape."""
    words = line.split()
    return {
        "chars": len(line),
        "words": len(words),
        "longest_word": max(len(w.strip(".,;")) for w in words),
        "has_digit": any(ch.isdigit() for ch in line),
        "digest": digest(line),
    }


def main(argv: list[str]) -> int:
    line = entry_line()
    if "--selftest" in argv:
        again = entry_line()
        assert again == line and digest(again) == digest(line)
        report = audit(line)
        assert report["chars"] == len(line)
        print(f"selftest ok: {len(line)}/{LIMIT} chars, digest {digest(line)}")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {path}: {len(line)}/{LIMIT} chars, digest {digest(line)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
