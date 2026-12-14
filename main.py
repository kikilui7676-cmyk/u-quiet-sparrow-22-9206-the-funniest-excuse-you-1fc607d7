"""Oversleeping excuse entry: one line, written deterministically."""

import os
from pathlib import Path

WAKE_TIME = "9:17"
ALARM_TIME = "6:30"
WASH_TEMP = "40°"


def compose_excuse() -> str:
    # The alarm survived; it just changed appliances overnight.
    opening = f"I woke at {WAKE_TIME} to my {ALARM_TIME} alarm on spin cycle"
    laundry = "with my jeans and phone in the washing machine"
    ending = f"at {WASH_TEMP}."
    return " ".join((opening, laundry, ending))


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path.cwd()


def main() -> None:
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    payload = compose_excuse() + "\n"
    (destination / "entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
