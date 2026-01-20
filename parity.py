T=int(input())
res=[]
for i in range(T):
    n=int(input())
    s=0
    while(n>0):
        s+=n%2
        n//=2
    res.append(s)
for x in res:
    if x%2: print('odd')
    else:print('even')