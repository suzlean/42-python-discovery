#!/bin/env python3
import sys
import re

if len(sys.argv) != 2:
    print("none")
else:
    match = re.findall(r'z', sys.argv[1])
    print("".join(match))