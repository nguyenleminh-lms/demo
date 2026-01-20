T=int(input())
res=[]
for i in range (T):
    n,p=map(int, input().split())
    if n<p: res.append(0)
    else:
        cnt=0
        for j in range(p,n+1):
            x=j
            while x%p==0:
                cnt+=1
                x=x//p
        res.append(cnt)
for kq in res:
    print(kq)