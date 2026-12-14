import os
import subprocess
import sys
import tempfile
from pathlib import Path

import main


def test_line_shape():
    assert 1 <= len(main.LINE) <= 200
    assert "\n" not in main.LINE and "\r" not in main.LINE
    assert main.LINE == main.LINE.strip()


def test_clock_voice():
    words = main.LINE.lower().replace(",", " ").replace(".", " ").split()
    assert "i" in words or "i've" in words or "me" in words  # first person
    assert "12:00" in main.LINE  # concrete clock-display anchor
    assert "you" in words  # addressed to the owner


def test_script_writes_file():
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "sub" / "entry.txt"
        env = dict(os.environ, ENTRY_OUTPUT=str(out))
        here = Path(__file__).resolve().parent
        res = subprocess.run([sys.executable, str(here / "main.py")], env=env,
                             capture_output=True, text=True, check=True)
        assert res.stdout.strip() == main.LINE
        assert out.read_text(encoding="utf-8").strip() == main.LINE


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print("PASS", t.__name__)
    print(f"{len(tests)} passed")
