id_max=0
a=int(input())
Max=a
k=0
while a!=0:
    k+=1
    a=int(input())
    if a>Max:
        Max,id_max=a,k
print("Index Max Element:",id_max)