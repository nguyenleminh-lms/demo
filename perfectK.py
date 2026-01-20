def Sumdigits(x):
    s = 0
    while x:
        s += x % 10
        x //= 10
    return s

k = int(input())
x = 18

while k:
    x += 1
    if Sumdigits(x) == 10:
        k -= 1

print(x)