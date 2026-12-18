#!/usr/bin/env python3
import sys

def downcase_it (string):
    return string.lower()

if len(sys.argv) > 1 :
   for param in sys.argv:
      print(downcase_it(param))

else:
    print("none")