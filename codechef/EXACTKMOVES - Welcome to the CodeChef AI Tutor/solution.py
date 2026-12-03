# cook your dish here
t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    q=n//2
    r=n%2
    if q+r!=k:
        print("NO")
    else:
        print("YES")
None keyword
nonlocal keyword
not keyword
NotImplemented keyword
unicode keyword