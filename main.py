"""The Funniest Excuse for Missing a Meeting: one line, written to /output/entry.txt."""

import os
from pathlib import Path

LINE = "I thought your meeting invite was a phishing test, so I deleted it and made IT proud."


def write_entry() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
