def f(x,k):
    return (x//k)
n,m,a,b=map(int,input().split())
u=f(b,n)-f(a-1,n)
v=f(b,m)-f(a-1,m)
print(u-v)