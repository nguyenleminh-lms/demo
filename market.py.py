n,k=map(int,input().split())
if(k==1):
    print(round(n/(k*2)))
else:
    if(k<n):
        print(round(n/(k*2+1)))
    else:
        print(0)

