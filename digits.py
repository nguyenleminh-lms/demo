T=int(input())
res=[]
for i in range (T):
    n=int(input())
    while n>=10:
        m=n
        s=0
        while m>0:
            s+=m%10
            m=m//10
        n=s
    res.append(n)
for kq in res:
    print(kq)