n,m=map(int,input().split())
s=int(input())
cnt=0
a=2*(m+n-2)
while s>=a and a>0:
    cnt+=1
    s-=a
    a-=8
print(cnt)