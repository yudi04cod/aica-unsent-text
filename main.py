#!/usr/bin/env python3
"""Entry for make.fun competition u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad."""
import os
from pathlib import Path

TEXT = 'I still have your spare key in my coat pocket, and every time I reach for my gloves I almost text you just to have a reason to give it back.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
