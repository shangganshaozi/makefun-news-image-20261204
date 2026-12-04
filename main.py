#!/usr/bin/env python3
"""make.fun entry: "Sum up 4 December's world news in one image".

Writes the entry image to /output/entry.png.
Deterministic by construction: it copies the image held in this repository,
so two runs of the program write exactly the same bytes. No network access.
Python standard library only.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "news-image.png")
DST = os.path.join("/output", "entry.png")


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    sys.exit(main())
