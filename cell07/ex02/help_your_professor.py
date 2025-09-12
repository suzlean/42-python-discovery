#!/bin/env python3

def average(students):
    count_students = len(students)
    total_score = sum(students.values())
    avg_score = total_score / count_students
    return avg_score
    


class_3B = {
    "marine": 18,
    "jean": 15,
    "coline": 8,
    "luc": 9
    }
class_3C = {
    "quentin": 17,
    "julie": 15,
    "marc": 8,
    "stephanie": 13
    }

print(f"Average for class 3B: {average(class_3B)}.")
print(f"Average for class 3C: {average(class_3C)}.")