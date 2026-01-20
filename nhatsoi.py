n, k = map(int, input().split())
res = 0

for x in list(map(int,input().split())):
    res += (x//k) + (1 if x % k > 0 else 0)

print(res//2 + (1 if res % 2 > 0 else 0))
