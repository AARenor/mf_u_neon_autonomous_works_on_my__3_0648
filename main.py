"""Write the works-on-my-machine excuse for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = (
    "My install guide is a photo of the desk where it runs. "
    "The desk is doing most of the work."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")
    )
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
