def rec(n, a):
    if n == 1:return 4
    if n == 2:return 7
    if a[n] != -1:return a[n]
    if n % 2:a[n] = rec(n//2,a)*10+4
    else:a[n] = rec(n//2-1,a)*10+7
    return a[n]

res=[]
T=int(input())
for i in range (T):
    n=int(input())
    a=[-1]*1000
    res.append(rec(n,a))
    T-=1
for kq in res:
    print (kq)