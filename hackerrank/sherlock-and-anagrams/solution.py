#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'sherlockAndAnagrams' function below.
#
# The function is expected to return an INTEGER.
# The function accepts STRING s as parameter.
#

def sherlockAndAnagrams(s):
    d={}
    ans=0
    for i in range(len(s)):
        for j in range(i+1,len(s)+1):
            sub=''.join(sorted(s[i:j]))
            if sub in d:
                ans+=d[sub]
            if sub in d:
                d[sub]+=1
            else:
                d[sub]=1
    return ans
        

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        s = input()

        result = sherlockAndAnagrams(s)

        fptr.write(str(result) + '\n')

    fptr.close()
