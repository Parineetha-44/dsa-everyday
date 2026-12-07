#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'checkMagazine' function below.
#
# The function accepts following parameters:
#  1. STRING_ARRAY magazine
#  2. STRING_ARRAY note
#

def checkMagazine(magazine, note):
    freq1={}
    freq2={}
    for i in range(m):
        if magazine[i] in freq1:
            freq1[magazine[i]]+=1
        else:
            freq1[magazine[i]]=1
    for j in range(n):
        if note[j] in freq2:
            freq2[note[j]]+=1
        else:
            freq2[note[j]]=1
    for x in freq2:
        if x not in freq1:
            print("No")
            return
        if freq2[x]>freq1[x]:
            print("No")
            return
    print("Yes")
if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()

    m = int(first_multiple_input[0])

    n = int(first_multiple_input[1])

    magazine = input().rstrip().split()

    note = input().rstrip().split()

    checkMagazine(magazine, note)
