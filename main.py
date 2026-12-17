#!/usr/bin/env python3
"""Write the one-line late-to-work excuse entry."""

import os
from pathlib import Path


ENTRY = "Sorry, I locked myself out in my pajamas and climbed through my own kitchen window like a very tired burglar."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
