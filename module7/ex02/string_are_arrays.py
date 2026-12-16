#!/usr/bin/env python3
import sys

if len(sys.argv) != 2:
    print("none")
else:
    text = sys.argv[1]
    z_chars = [ch for ch in text if ch == "z"]
    if not z_chars:
        print("none")
    else:
        print("".join(z_chars))