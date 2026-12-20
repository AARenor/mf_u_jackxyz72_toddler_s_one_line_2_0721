"""Write one bedtime-negotiation line to the make.fun output folder."""

import os
import sys
from pathlib import Path

TEXT = "If you sing the good-night song twice, the second one is for the dark, because it gets lonely."


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    entry = dest / "entry.txt"
    entry.write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
