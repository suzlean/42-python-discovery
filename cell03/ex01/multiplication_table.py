#!/usr/bin/env python3

a = input("Enter a number\n")
b = int(a)
i = 0
while i < 10:
    c = i*b
    print(i, "x", a, "=", c)
    i += 1