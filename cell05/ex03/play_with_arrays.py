#!/usr/bin/env python3
import array as arr

array1 = arr.array('i', [2, 8, 9, 48, 8, 22, -12, 2])
array_set = set()
array2 = []
#array2 = [x + 2 for x in array1 if x > 5 and if not (x in array_set)]

for x in array1:
    if x > 5 and x not in array_set:
        array2.append(x + 2)
        array_set.add(x)

print("Original array: ", list(array1))
print("New array: ", array2)