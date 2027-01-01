#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'plusMinus' function below.
#
# The function accepts INTEGER_ARRAY arr as parameter.
#

def plusMinus(arr):
    p=n=z=0
    s=len(arr)
    for i in arr:
        if(i>0):
            p+=1
        elif(i<0):
            n+=1
        elif(i==0):
            z+=1
    print(f"{p/s:.6f}")
    print(f"{n/s:.6f}") 
    print(f"{z/s:.6f}")
if __name__ == '__main__':
    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    plusMinus(arr)
