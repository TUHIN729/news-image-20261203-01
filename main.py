#!/usr/bin/env python3
"""news-image-20261203 entry (Python 3.13, standard library only).

Copies the entry image beside this file to /output/entry.png
(or $MAKEFUN_OUTPUT_DIR/entry.png when set), creating the directory
if needed. The program writes the same bytes on every run.

Run it with: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(data: bytes):
    """Width/height from a PNG IHDR or a JPEG frame header, else None."""
    png_sig = b"\x89PNG\r\n\x1a\n"
    if len(data) >= 24 and data[:8] == png_sig and data[12:16] == b"IHDR":
        w, h = struct.unpack(">II", data[16:24])
        return w, h
    if len(data) < 3 or data[0] != 0xFF or data[1] != 0xD8 or data[2] != 0xFF:
        return None
    # Walk JPEG segments to the first frame header (SOF0-SOF15, not DHT/JPG/DAC).
    at = 2
    while at + 9 <= len(data) and data[at] == 0xFF:
        marker = data[at + 1]
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            at += 2
            continue
        seg_len = (data[at + 2] << 8) | data[at + 3]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            h = (data[at + 5] << 8) | data[at + 6]
            w = (data[at + 7] << 8) | data[at + 8]
            return w, h
        at += 2 + seg_len
    return None


def picture_refusals(path: Path):
    """Each gate limit the picture is past, one line each, under a header line."""
    data = path.read_bytes()
    nbytes = len(data)
    size = picture_size(data[: 4 * 1024 * 1024])
    name = path.name
    found = []
    if nbytes > MAX_BYTES:
        found.append(f"picture cap: {name} is {nbytes:,} bytes (max {MAX_BYTES:,})")
    if size is None:
        found.append(
            f"picture: {name} is neither a PNG nor a JPEG whose size can be "
            "read (by its first bytes, whatever its name says)"
        )
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        found.append(
            f"picture cap: {name} is {size[0]}x{size[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    elif size[0] < 1 or size[1] < 1:
        found.append(f"picture cap: {name} is {size[0]}x{size[1]} pixels (min 1x1)")
    if not found:
        return []
    facts = f"{nbytes:,} bytes" if size is None else f"{nbytes:,} bytes, {size[0]}x{size[1]} pixels"
    header = (
        f"main.py: copied {name} ({facts}), but the gate refuses it "
        f"({len(found)} {'reason' if len(found) == 1 else 'reasons'}):"
    )
    return [header] + [f"  {line}" for line in found]


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out_dir / "entry.png")
    # The gate refuses a picture past its limits, not this program, which
    # copies it either way; it names on stderr each limit entry.png is past.
    for line in picture_refusals(SRC):
        print(line, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
