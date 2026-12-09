import os
from pathlib import Path

LINE = (
    "I bought a robot vacuum, then taped its remote to my forehead "
    "so I could start it by nodding without lifting my phone hand."
)


def run():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination.mkdir(parents=True, exist_ok=True)
    entry_file = destination / "entry.txt"
    entry_file.write_text(LINE, encoding="utf-8", newline="")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    run()
