#!/usr/bin/env python3

print("Enter the first number:")
a = input()
print("Enter the second number:")
b = input()
c = int(a) * int(b)

print(a, "x", b, "=", c)
if c > 0:
    print("The result is positive.")
elif c < 0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")