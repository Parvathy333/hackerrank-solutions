#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'biggerIsGreater' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING w as parameter.
#

def biggerIsGreater(w):
    # Write your code here
    a = list(w)
    n = len(a)

    i = n - 2

    while i >= 0 and a[i] >= a[i + 1]:
        i -= 1

    if i == -1:
        return "no answer"

    j = n - 1

    while a[j] <= a[i]:
        j -= 1

    a[i], a[j] = a[j], a[i]

    a[i + 1:] = reversed(a[i + 1:])

    return "".join(a)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    T = int(input().strip())

    for T_itr in range(T):
        w = input()

        result = biggerIsGreater(w)

        fptr.write(result + '\n')

    fptr.close()
