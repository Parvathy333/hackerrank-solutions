#!/bin/python3

import math
import os
import random
import re
import sys
from collections import Counter
#
# Complete the 'steadyGene' function below.
#
# The function is expected to return an INTEGER.
# The function accepts STRING gene as parameter.
#

def steadyGene(gene):
    # Write your code here
    n = len(gene)
    t = n // 4
    c = Counter(gene)

    if all(c[i] == t for i in "ACGT"):
        return 0
    m = n
    l = 0
    for r in range(n):  
        c[gene[r]] -= 1

        while l < n and all(c[i] <= t for i in "ACGT"):
            m = min(m, r - l + 1)
            c[gene[l]] += 1
            l += 1
    return m
    
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    gene = input()

    result = steadyGene(gene)

    fptr.write(str(result) + '\n')

    fptr.close()
