#!/bin/env python3
import sys

try:
    if len(sys.argv) != 3:
        print("none")
    else:
        a = int(sys.argv[1])
        b = int(sys.argv[2]) + 1
        array = list(range(a, b))
        print(array)
except ValueError:
    print("Error")