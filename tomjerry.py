T=int(input())
res=[]
for i in range (T):
    n=int(input())
    res.append((n-1)%2)
for kq in res:
    print(kq)