n=int(input())
def sqrt(n):
    x = int(n ** 0.5)
    return x * x == n

def tongall(n):
    sum = 0
    while (n != 0):
        sum += n % 10
        n //= 10
    return sum

tong=tongall(n)
if sqrt(tong):
    print("YES")
else:
    print("NO")
