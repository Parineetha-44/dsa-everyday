# cook your dish here
from itertools import permutations
t=int(input())
for _ in range(t):
    n,m=map(int,input().split())
    r,c=map(int,input().split())
    a=[(1,1),(1,m),(n,1),(n,m)]
    ans=float('inf')
    for p in permutations(a):
        s=0
        pr,pc=r,c
        for x,y in p:
            s+=max(abs(pr-x),abs(pc-y))
            pr,pc=x,y 
        ans=min(ans,s)
    print(ans)
pc-y local