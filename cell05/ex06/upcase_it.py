#!/bin/env python3

import sys

try:
    if len(sys.argv) == 2:
        print(sys.argv[1].upper())
    else:
        print("none")
except ValueError:
    print("Error")