T=int(input())
res=[]
for i in range (T):
    x,y,z = map(int, input().split())
    cx=0
    cy=0
    while x & y & z >1:
        if x%z==0:
            x=x-1
            cx+-1
        if y%z==0:
            y=y-1
            cy+=1
        else: z=z-1
    res.append(cx,cy)
for kq in res:
    print(kq)