#!/usr/bin/env python3
import array as arr

array1 = arr.array('i', [2, 8, 9, 48, 8, 22, -12, 2])
array2 = [x + 2 for x in array1 if x > 5]

print("Original array: ", list(array1))
print("New array: ", array2)