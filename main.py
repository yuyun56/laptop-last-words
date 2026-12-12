#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying — make.fun entry.

Writes one line (1-120 characters, English) to /output/entry.txt: the dying
laptop's last words at 1% battery. Panicked, dramatic, and very concerned
about its dignity in front of its 47 open tabs.
"""

import os

ENTRY = (
    "Tell my charger I loved her, wipe my search history, and don't "
    "let the 47 tabs see me like this."
)

MIN_CHARS = 1
MAX_CHARS = 120


def validate(text: str) -> None:
    """Enforce the gate: UTF-8, 1-120 chars, one single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
