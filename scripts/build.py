#!/usr/bin/env python3
"""Assemble standalone cinema.css from src/base-nebula-4d897f2.css and src/cinema-layer.css."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEBULA = ROOT / "src" / "base-nebula-4d897f2.css"
LAYER = ROOT / "src" / "cinema-layer.css"
OUT = ROOT / "cinema.css"

HEADER = """\
/*
 * Jellyfin Cinema v1.0.0
 * Dark OLED stylesheet for Jellyfin 12.x, Media Bar, and Jellyfin Enhanced
 * Copyright (c) 2026 Yonas Valentin (MIT License)
 * Base stylesheet derived from jellyfin-nebula @ 4d897f2 (Copyright (c) 2026 nemesbak, MIT License)
 */

"""


def build() -> None:
    nebula_lines = NEBULA.read_text(encoding="utf-8").splitlines()
    # Skip Google Fonts @import since Cinema targets system sans-serif / SF Pro directly.
    cleaned_nebula = "\n".join(
        line
        for line in nebula_lines
        if "fonts.googleapis.com" not in line
    ).strip()

    layer_text = LAYER.read_text(encoding="utf-8").strip()

    bundle = f"{HEADER}{cleaned_nebula}\n\n{layer_text}\n"
    OUT.write_text(bundle, encoding="utf-8")
    print(f"Wrote {OUT.name} ({len(bundle.encode('utf-8')):,} bytes)")


if __name__ == "__main__":
    build()
