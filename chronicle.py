a,n=map(int,input().split())
b=a+n
if a*b <= 0:
    if n>0:b=b+1
    else:b=b
print(b)