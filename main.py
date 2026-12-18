"""Emit a one-line status update from an agent stuck on day three."""

import os
from pathlib import Path

STATUS = (
    "Update: your five-minute task is on day three, so I have filed it "
    "as a dependent; it now gets weekends off and calls me Dad."
)


def emit() -> None:
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    target.write_text(STATUS, encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass


if __name__ == "__main__":
    emit()
