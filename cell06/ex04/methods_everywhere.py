#!/bin/env python3
import sys

def shrink():
    print(arg[:8])

def enlarge():
    argZ = arg + 'ZZZZZZZZ'
    print(argZ[:8])

if len(sys.argv) < 2:
    print("none")
else:
    for arg in sys.argv[1:]:
        if len(arg) >= 8:
            shrink()
        else:
            enlarge()