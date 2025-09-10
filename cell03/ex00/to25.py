#!/usr/bin/env python3

print("Enter a number less than 25")
a = input()
x = int(a)
if x >= 25:
    print("Error")
elif x < 25:
    while x <= 25:
        print("Inside the loop, my variable is", x)
        x += 1