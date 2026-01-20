k = int(input())
a, b = map(int, input().split())

x=(a-1)//k+1
y=(b-1)//k+1

z=abs(x-y)

print(z)

