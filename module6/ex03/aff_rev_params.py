#!/usr/bin/env python3
import sys
if len(sys.argv) >= 3:
    for argument in sys.argv[:0:-1]:
        print(argument)
else:
    print("none")