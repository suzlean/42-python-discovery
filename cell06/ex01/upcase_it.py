#!/bin/env python3
import sys

def upcase():
    if len(sys.argv) == 2:
        print(sys.argv[1].upper())
    else:
        print("none")

upcase()