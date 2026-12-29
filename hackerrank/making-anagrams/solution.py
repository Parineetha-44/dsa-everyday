#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'makingAnagrams' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. STRING s1
#  2. STRING s2
#

def makingAnagrams(s1, s2):
    i=0
    j=0
    c=0
    d={}
    for i in range(len(s1)):
        if s1[i] in d:
            d[s1[i]]+=1
        else:
            d[s1[i]]=1
    for i in range(len(s2)):
        if s2[i] in d and d[s2[i]]>0:
            c += 1
            d[s2[i]] -= 1
    return (len(s1)-c)+(len(s2)-c)
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s1 = input()

    s2 = input()

    result = makingAnagrams(s1, s2)

    fptr.write(str(result) + '\n')

    fptr.close()
