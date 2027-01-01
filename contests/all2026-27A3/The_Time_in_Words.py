#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'timeInWords' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. INTEGER h
#  2. INTEGER m
#

def timeInWords(h, m):
    # Write your code here
    words = ["zero", "one", "two", "three", "four", "five", "six",
             "seven", "eight", "nine", "ten", "eleven", "twelve",
             "thirteen", "fourteen", "fifteen", "sixteen",
             "seventeen", "eighteen", "nineteen", "twenty",
             "twenty one", "twenty two", "twenty three",
             "twenty four", "twenty five", "twenty six",
             "twenty seven", "twenty eight", "twenty nine"]

    if m == 0:
        return words[h] + " o' clock"
    elif m == 15:
        return "quarter past " + words[h]
    elif m == 30:
        return "half past " + words[h]
    elif m == 45:
        return "quarter to " + words[(h % 12) + 1]
    elif m < 30:
        if m == 1:
            return words[m] + " minute past " + words[h]
        return words[m] + " minutes past " + words[h]
    else:
        if 60 - m == 1:
            return words[60-m] + " minute to " + words[(h % 12) + 1]
        return words[60-m] + " minutes to " + words[(h % 12) + 1]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    h = int(input().strip())

    m = int(input().strip())

    result = timeInWords(h, m)

    fptr.write(result + '\n')

    fptr.close()
