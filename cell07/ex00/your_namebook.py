#!/bin/env python3

def array_of_names(names):
    cap_full = [] #create a new list 
    for first, last in names.items(): 
        cap_first = first.capitalize() #change the key
        cap_last = last.capitalize() #change the value
        cap_full.append(f"{cap_first} {cap_last}")
    return cap_full

persons = {
    "jean": "valjean", 
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
    }


persons = array_of_names(persons)
print(persons)