#!/bin/env python3
import sys

try: 
    x = len(sys.argv)
    print("Number of parameters: ", x - 1)
except ValueError:
    print("Error")