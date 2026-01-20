from math import gcd
a,b=map(int,input().split())
c,d=map(int,input().split())
m=a*d-b*c
n=b*d
def gcd(a,b):
    while b!=0: a,b=b,a%b
    return a

x=gcd(m,n)
m=m//x
n=n//x
print(m,n)