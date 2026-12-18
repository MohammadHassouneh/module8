#!/usr/bin/env python3
import sys

def shrink(string):
    return string[:8]

def enlarge(string):
    while len(string) < 8:
        string+="Z"
    return string

if len(sys.argv) > 1:

    for i in range(1,len(sys.argv)):

        if len(sys.argv[i]) > 8:

            print(shrink(sys.argv[i]))

        elif len(sys.argv[i]) < 8:

            print(enlarge(sys.argv[i]))
            
        else:

            print(sys.argv[i])        
else:
    print("none")    