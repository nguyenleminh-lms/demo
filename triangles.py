T=int(input())
res=[]
for i in range (T):
    n=int(input())
    k=1
    while k*(k+1)//2<n: k+=1
    if k*(k+1)//2==n:
        res.append(1)
    else:
        res.append(0)
for kq in res:
    print(kq)

