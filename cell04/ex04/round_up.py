#!/usr/bin/env python3
import math 

prompt = input("Give me a number: ")

try:
    p_float = float(prompt)
    p_round = math.ceil(p_float)
    print(p_round)
except ValueError:
    print("Error")