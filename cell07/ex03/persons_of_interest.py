#!/bin/env python3

def famous_births(hist_fig):
    # item[1] represents the sorting based on value
    sorted_fig = dict(sorted(hist_fig.items(), key=lambda item: item[1]["date_of_birth"] ))
    for fig in sorted_fig.values():
        name = fig["name"]
        date_of_birth = fig["date_of_birth"]
        print(f"{name} is a great scientist born in {date_of_birth}")

women_scientists = {
    "ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
    "cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
    "lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
    "grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
    }

famous_births(women_scientists)