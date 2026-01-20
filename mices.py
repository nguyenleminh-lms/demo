T=int(input())
res=[]
for i in range (T):
    n=int(input())
    a=[int(x) for x in input().split()]
    b=[int(x) for x in input().split()]
    a=sorted(a)
    b=sorted(b)
    m=0
    for k in range (n):
        m=max(m,abs(a[k]-b[k]))
    res.append(m)
for kq in res:
    print(kq)