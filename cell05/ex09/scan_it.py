#!/bin/env python3
import re
import sys

if len(sys.argv) != 3:
    print("none")
else:
    match = re.findall("the", sys.argv[2])
    print(len(match))