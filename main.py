#!/usr/bin/env python3
"""Entry point: copy the pre-rendered entry.png to the output directory.

Standard library only. The image is drawn in advance by the draw script
(news-image-20261206-draw.py, kept outside this repository); this program
only copies it, so the two grader runs write byte-identical output.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(OUT, "entry.png")

# Gate limits (RULES.txt): at most 1 MiB and 1024x1024. Refuse loudly on
# stderr instead of silently copying a picture the gate would reject.
size = os.path.getsize(SRC)
if size > 1048576:
    raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")
with open(SRC, "rb") as fh:
    head = fh.read(33)
if head[:8] != b"\x89PNG\r\n\x1a\n":
    raise SystemExit("entry.png is not a PNG")
width, height = struct.unpack(">II", head[16:24])
if width > 1024 or height > 1024:
    raise SystemExit(f"entry.png is {width}x{height}, over the 1024 cap")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(SRC, DST)

# Determinism self-check: the two grader runs must write the same bytes,
# so confirm the copy matches the source before exiting.
with open(SRC, "rb") as a, open(DST, "rb") as b:
    if a.read() != b.read():
        raise SystemExit("copied entry.png does not match the source")
