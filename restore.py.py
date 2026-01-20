import math

gab = float(input())
gac = float(input())
gbc = float(input())

c=math.sqrt((gbc*gbc)/((gab*gab)/(gac*gac)))
a=(gac*gac)/c
b=(gbc*gbc)/c

print("{:.6f}".format(a))
print("{:.6f}".format(b))
print("{:.6f}".format(c))