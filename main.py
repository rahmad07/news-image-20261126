#!/usr/bin/env python3
"""Entrypoint for the news-image-20261126 entry.

Copies the pre-rendered front page (entry.png, drawn by generate.py) to the
grader's output directory. Standard library only, no network, deterministic:
both runs write the same bytes.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(here, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
