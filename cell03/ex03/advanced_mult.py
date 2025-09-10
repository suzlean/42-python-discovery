#!/usr/bin/env python3
import sys

if len(sys.argv) > 1: 
    print("none")
else:
    x = 0
    while x < 11: 
        print("Table de", x, end= ": ")
        for i in range(0, 11):
            print(x*i, end= " ") 
        print(end= "\n")
        x += 1
