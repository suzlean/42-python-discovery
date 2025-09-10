#!/usr/bin/env python3

prompt = input("Give me a number: ")
try:
    p_float = float(prompt)
    result = p_float.is_integer()

    if result == True:
        print("This number is an integer.")
    if result == False:
        print("This number is a decimal.")
except ValueError:
    print("Error")