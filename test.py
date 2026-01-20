import time
t=time.time()
s=0
for i in range(int(1e8+1)):
    s+=1
print(s)
print("thời gian chạy:",time.time()-t)