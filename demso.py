def f(s):
    if s<10:
        return s
    ret=s//10+9
    c=s
    while c>=10:
        c//=10    
    if c>(s%10):
        ret-=1
    
    return ret

l, r = map(int, input().split())
print(f(r)-f(l-1))