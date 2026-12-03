# cook your dish here
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    m=sum(a)-max(a)
    for i in range(n):
        a[i]=a[i]*2
        f=sum(a)-max(a)
        if f>m:
            m=f
        a[i]=a[i]//2
    print(m)
super keyword