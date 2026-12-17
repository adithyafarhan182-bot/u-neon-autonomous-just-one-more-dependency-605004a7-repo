"""Write the one-line entry for the make.fun bounty."""

import os
from pathlib import Path

LINE = (
    "Just one more tiny helper to check if a number is odd \u2014 "
    "its maintainer vanished in 2019, so mathematics finally has a stable API."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
