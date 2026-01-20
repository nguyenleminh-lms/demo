a,b=map(int,input().split())
if a>b:
    ans=1
    while ans%b!=b-1:
        ans+=a
else:
    ans=b-1
    while ans%a!=1:
        ans +=b
print(ans)