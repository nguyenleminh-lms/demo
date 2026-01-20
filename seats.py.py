n,m=map(int,input().split())

if (n > m):
    if (n + m) % 2 == 0:
        print(m * 2)
    else:
        print(m * 2 + 1)
elif (n < m):
    if (n + m) % 2 == 0:
        print(n * 2)
    else:
        print(n * 2 + 1)

