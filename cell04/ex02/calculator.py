#!/usr/bin/env python3

prompt1 = input("Give me the first number: ")
prompt2 = input("Give me the second number: ")
try:
    a = int(prompt1)
    b = int(prompt2)
    print("Thank you!")
    print(a, "+", b, "=", a + b)
    print(a, "-", b, "=", a - b)
    print(a, "/", b, "=", a / b)
    print(a, "*", b, "=", a * b)
except ValueError:
    print("Error")