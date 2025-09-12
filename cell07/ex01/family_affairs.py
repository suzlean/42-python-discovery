#!/bin/env python3

def find_the_redheads(family_dict):
    filter_red = {key for key, val in family_dict.items()
        if val == "red"}
    red_list = list(filter_red) #make it a list so output is square brackets
    return red_list
    

dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette", 
    "david": "red", 
    "franck": "red"
}

print(find_the_redheads(dupont_family))