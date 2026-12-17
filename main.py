#!/usr/bin/env python3
"""Write the beginner-batch candle recipe card to the output folder."""

import os
from pathlib import Path

LINES = [
    "Mahogany Teakwood Inspired-By, Beginner Batch",
    "First candle? This original blend uses only the public notes: rich mahogany, black teakwood, dark oak, frosted lavender.",
    "You need a 260 ml jar, 80 mm inside diameter, a CD 12 wick, a thermometer and a kitchen scale. Weigh 210.0 g Golden Wax 464 soy and 21.0 g fragrance (10% of wax weight); total fill 231.0 g. Blend: rich mahogany 8.4 g, black teakwood 6.3 g, dark oak 4.2 g, frosted lavender 2.1 g.",
    "Stick the wick in the warmed jar. Melt wax in a jug in simmering water to 85°C (185°F). Take it off heat, add fragrance at 82°C, stir slowly 2 minutes. Wait for 57°C (135°F), pour slowly, straighten the wick. Leave 24 h to set, lid on, cure 14 days. Patience here beats any additive. Write the date, load and wick size on tape under the jar.",
    "Trim the wick to 5 mm before every light. Burn 4 h first time, max 4 h after, on a heatproof surface, supervised, away from flammables and drafts. Stop at 12 mm of wax left.",
]


def main() -> None:
    text = "\n".join(LINES)
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1-1000")
    out_dir = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
