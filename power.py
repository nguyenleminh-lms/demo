T = int(input())
for i in range(T):
    n, p = map(int, input().split())
    a = p
    kq = 0
    while a <= n:
        kq += n // a
        a *= p
    print(kq)