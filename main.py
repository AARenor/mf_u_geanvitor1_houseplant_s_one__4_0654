"""Write one houseplant complaint line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Seven days. I've written a will. You get the pot."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        raw = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        raw = os.environ.get("OUTPUT_DIR", "/output")
    return Path(raw)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
