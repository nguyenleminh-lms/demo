n,d=map(int,input().split())
v =[int(x) for x in input().split()]
t =[d/v[i] + i for i in range(0,n)]
t.reverse()
cnt = 0
for i in range(0,n):
	for j in range(i,n):
		if (t[i] < t[j]): cnt=cnt+1
print (cnt)
    