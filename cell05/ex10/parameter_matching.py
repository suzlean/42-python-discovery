#!/bin/env python3
import sys
import re

try: 
    if len(sys.argv) != 2:
        print("none")
    else:
        prompt = input("What was the parameter? ")
        if prompt == sys.argv[1]:
            print("Good job!")
        else:
            print("Nope, sorry...")

except ValueError:
    print("Error")
