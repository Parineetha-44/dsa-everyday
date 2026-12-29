#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'isValid' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def isValid(s):
    d={}
    ans=[]
    for i in range(len(s)):
        if s[i] in d:
            d[s[i]]+=1
        else:
            d[s[i]]=1
    p=list(d.values())
    q=set(p)
    if len(q)>2:
        return"NO"
    if len(q)==1:
        return "YES"
    if len(q)==2:
        a=min(p)
        b=max(p)
        if(a==1 and p.count(a)==1) or (b-a==1 and p.count(b)==1):
            return "YES"
        else:
            return "NO"
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = isValid(s)

    fptr.write(result + '\n')

    fptr.close()
