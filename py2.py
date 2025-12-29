import math

def ar_tr(a):
    return (math.sqrt(3) / 4) * a**2

def ar_hx(a):
    return 6 * ar_tr(a)

a = 6
print(ar_hx(a))

for i in range(3):
    s1 = float(input())
    s2 = float(input())
    print(s1 * s2)