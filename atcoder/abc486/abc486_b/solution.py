n,m=map(int,input().split())
a=list(map(int,input().split()))
for i in range(m):
    ai,bi=map(int,input().split())
    a.remove(ai)
    a.append(bi)    
print(*sorted(a))
