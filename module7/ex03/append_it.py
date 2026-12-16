#!/usr/bin/env python3
import sys

params = sys.argv[1:]
if not params:
    print("none")
else:
    for param in params:
        if param.endswith("ism"):
            continue
        print(f"{param}ism")
