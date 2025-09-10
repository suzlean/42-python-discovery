#!/usr/bin/env python3

print("Please enter a number:")
x = input()
a = int(x)
if a < 0:
    print("This number is negative.")
if a > 0:
    print("This number is positive.")
elif a == 0:
    print("This number is both positive and negative.")