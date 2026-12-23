"""Emit a single-line excuse from a nearly empty phone."""

import os
from pathlib import Path


# Final wording: the grievance list builds to the last-word reveal.
LAST_WORDS = (
    "1% is generous after you made me navigate 40 miles, translate a menu, "
    "and be the flashlight you used to look for me."
)


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LAST_WORDS, encoding="utf-8")


if __name__ == "__main__":
    main()
