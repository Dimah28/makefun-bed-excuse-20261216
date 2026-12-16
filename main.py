"""Write the bed's own excuse for not letting its owner get up."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

ENTRY = (
    "I'm not holding you hostage, I'm returning the favor: you climbed in "
    "at 2 a.m. whispering 'just five minutes,' so the blanket and I are "
    "simply honoring the contract."
)


def validate_entry(text):
    assert 1 <= len(text) <= 280, len(text)
    assert text.strip()
    assert "\n" not in text
    return text


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validate_entry(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
