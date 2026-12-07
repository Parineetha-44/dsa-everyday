#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'minimumBribes' function below.
#
# The function accepts INTEGER_ARRAY q as parameter.
#

def minimumBribes(q):
    c=0
    for i in range(len(q)):
        og=q[i]-1
        ac=i
        if og-ac>2:
            print("Too chaotic")
            return
        for j in range(max(0,q[i]-2),i):
            if q[j]>q[i]:
                c+=1
    print(c)
        
if __name__ == '__main__':
    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        q = list(map(int, input().rstrip().split()))

        minimumBribes(q)
