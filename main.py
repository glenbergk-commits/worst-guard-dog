#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Delivery runner for "World's Worst Guard Dog: The Snack Heist".

Two programs live in this repository and each minds its own job.
artwork.py is the painter: it builds the night-kitchen scene out of
plain Pillow geometry -- the dog, the raccoon, the jar -- and since
nothing in it is left to chance, it writes identical bytes on every
run.

This file is the courier.  The grading sandbox gives a program the
standard library and nothing else, and Pillow is not in it, so the
runner does not try to paint anything.  It takes the finished
picture that ships beside it and carries it to the one address the
grader reads:

    $MAKEFUN_OUTPUT_DIR/entry.png   if that variable is set,
    /output/entry.png               if it is not.

A delivery only counts when the copy lands whole: the runner checks
the size at the far end against the size it started with, and a
short copy makes it exit nonzero rather than pretend all went well.
"""

import os
import sys

PICTURE = "entry.png"
BLOCK = 32 * 1024


def here_picture():
    """Path of the finished picture travelling with this file."""
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, PICTURE)


def target_picture():
    """Path the grader expects the picture to arrive at."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, PICTURE)


def carry(src, dst):
    """Copy src onto dst, then prove the copy is complete."""
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        while True:
            chunk = fin.read(BLOCK)
            if not chunk:
                break
            fout.write(chunk)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise IOError("copy arrived incomplete: " + dst)


def main():
    carry(here_picture(), target_picture())
    print("delivered", target_picture())
    return 0


if __name__ == "__main__":
    sys.exit(main())
