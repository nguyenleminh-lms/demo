def rec(n, a):
    if n == 1:return 4
    if n == 2:return 7
    if a[n] != -1:return a[n]
    if n % 2:a[n] = rec(n // 2, a) * 10 + 4
    else:a[n] = rec(n // 2 - 1, a) * 10 + 7
    return a[n]

t = int(input())
res = []
while t > 0:
    n = int(input())
    a = [-1] * (n + 1)
    res.append(rec(n, a))
    t -= 1

for kq in res:
    print(kq)