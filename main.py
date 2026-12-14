"""Write the one-line oversleeping excuse to the entry file."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry — my toddler hid my alarm in her toy oven; "
    "it went off at 9, smelling of plastic muffins."
)


def entry_path() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        return Path(folder) / "entry.txt"
    return Path("./entry.txt")


def main() -> None:
    if len(EXCUSE) > 120:
        raise ValueError("excuse exceeds the 120-character limit")
    target = entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
