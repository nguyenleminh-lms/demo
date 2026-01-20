def solve(S):
    a = len(set(S))
    b = max((S[i: j] for i in range(len(S)) for j in range(i + 1, len(S) + 1) if S[i: j] == S[i: j][::-1]), key=len)
    return a, b

S = input()
a, b = solve(S)
print(a)
print(len(b))