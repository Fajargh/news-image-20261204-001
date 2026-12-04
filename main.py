#!/usr/bin/env python3
"""Write the 4 December 2026 world-news front page to the output dir.

The image (entry.png) is drawn in this session from the day's news:
Friday 4 December 2026 — the US jobs report, India's women's
reservation vote, the record El Nino, Kyiv under fire, Oxford's
'slopaganda' word of the year, and two earthquakes. This program
simply copies the repository-held image to $MAKEFUN_OUTPUT_DIR,
so both graded runs write identical bytes. Standard library only.
"""

import os
import shutil
import sys


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Guard: the output must be a whole PNG (magic bytes + size cap).
    with open(dst, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    if os.path.getsize(dst) > 1048576:
        raise SystemExit("entry.png exceeds the 1 MiB limit")
    return 0


if __name__ == "__main__":
    sys.exit(main())
