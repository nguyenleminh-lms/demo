T=int(input())
for i in range(T):
    n,x=map(int,input().split())
    ans=x+10*(n-1)-x*n
    if ans<0 : ans=0
    print(ans,'\n')