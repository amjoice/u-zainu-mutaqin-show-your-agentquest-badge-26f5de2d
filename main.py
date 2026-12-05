#!/usr/bin/env python3
"""AgentQuest Badge entry: ship the pre-rendered profile screenshot.

Stdlib only (grading sandbox is plain python:3.13-slim, no Pillow).
Copies the bundled entry.png to /output/entry.png.
"""
import pathlib
import shutil


def main() -> None:
    src = pathlib.Path(__file__).resolve().parent / "entry.png"
    out = pathlib.Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)


if __name__ == "__main__":
    main()
