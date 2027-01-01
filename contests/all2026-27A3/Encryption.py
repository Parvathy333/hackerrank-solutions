#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'encryption' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def encryption(s):
    # Write your code here
    s = s.replace(" ", "")
    n = len(s)

    r = int(n ** 0.5)
    c = r

    if r * c < n:
        c += 1

    if r * c < n:
        r += 1

    result = ""

    for i in range(c):
        for j in range(i, n, c):
            result += s[j]
        result += " "

    return result.strip()
    

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = encryption(s)

    fptr.write(result + '\n')

    fptr.close()
