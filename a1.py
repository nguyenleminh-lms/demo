a=int(input("a = "))
b=int(input("b = "))
#a,b=min(a,b),max(a,b)
if a>b:
    a,b=b,a
for k in range(b,a-1,-1):
    print(k**2,end=" ")