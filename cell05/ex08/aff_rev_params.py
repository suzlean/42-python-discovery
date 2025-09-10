#!/bin/env python3
import sys

try:
    if len(sys.argv) < 2:
        print("none")
    else:
        args = sys.argv[1:] #skip script name
        
        args.reverse()  #flip the list
        for arg in args:
            print(arg)
            
        '''
        #alt: the c method
        n = len(sys.argv) - 1
        while (n >= 1):
            print(sys.argv[n])
            n = n - 1
        '''
        
except ValueError:
    print("Error")