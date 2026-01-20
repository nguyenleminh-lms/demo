from datetime import datetime
s=str(datetime.now())
m=s.find('.')
print(s[:m])