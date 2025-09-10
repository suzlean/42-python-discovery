#!/usr/bin/env python3
a = input("Type a number:\n")
x = int(a)

try:
    if x == 0:
        print("This number is equal to zero.")
    else:
        print("This number is different from zero.")
except ValueError:
    print("Please input a number value.")