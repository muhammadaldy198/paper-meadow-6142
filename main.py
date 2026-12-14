"""make.fun entry: the alarm clock's one-line excuse for not waking you."""
import os
from pathlib import Path

LINE = "The power blinked at 3 A.M., so I've been flashing 12:00 all night, waiting for you to wake up and tell me what time it is."


def write_entry(path=None):
    target = Path(path or os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(LINE.encode("utf-8"))  # exact text, no trailing newline
    return target


if __name__ == "__main__":
    write_entry()
    print(LINE)
