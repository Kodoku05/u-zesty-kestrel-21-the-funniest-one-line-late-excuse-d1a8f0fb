"""Write a single late excuse for the make.fun program/v1 harness."""

import os
from pathlib import Path


EXCUSE = "Sorry I'm late, I had to buy my own keys back from a toddler with a fistful of raisins."


def main() -> None:
    if not 1 <= len(EXCUSE) <= 160 or not EXCUSE.strip():
        raise ValueError("Excuse must contain 1 to 160 nonblank characters.")
    if len(EXCUSE.splitlines()) != 1 or any(char in EXCUSE for char in "\r\n"):
        raise ValueError("Excuse must be a single line.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
