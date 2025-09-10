#!/bin/env python3

import sys

if len(sys.argv) < 2:
    print("none")
else:
    print("parameters:", len(sys.argv) - 1)
    for n , arg in enumerate(sys.argv[1:]):
        print(f"{arg} : {len(arg)}")
     