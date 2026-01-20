T=int(input())
res=[]
for i in range (T):
    x,y,n = map(int, input().split())
    if n%2 :
        x*=2
        res.append(max(x,y)//min(x,y))
for kq in res:
    print(kq)