#!/usr/bin/env python3
"""Nightshift tagline: print the tagline from tagline.txt to stdout."""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "tagline.txt"), encoding="utf-8") as f:
        tagline = f.read().strip()
    print(tagline)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "tagline.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(tagline + "\n")
        os.chmod(out_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
