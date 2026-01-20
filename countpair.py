res=[]
T=int(input())
for i in range (T):
    K=int(input())
    n=K//2
    if K%2: res.append(n*n)
    else: res.append(n*(n-1))
for kq in res:
    print(kq)    