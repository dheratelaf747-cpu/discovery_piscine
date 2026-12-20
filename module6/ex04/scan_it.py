#!/usr/bin/env python3
import sys
if len(sys.argv) == 3:
    keyword = sys.argv[1]
    text = sys.argv[2]

    if keyword in text:
        print(text.count(keyword))
    else:
        print("none")
else:
    print("none")