import math

def ar_rt(a, b):
    return 0.5 * a * b

def ar_t(a, b, c):
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))

x, y, z, t = 3, 4, 5, 6
dg = math.sqrt(x**2 + y**2)
res = ar_rt(x, y) + ar_t(z, t, dg)
print(res)

n = int(input())
o = oct(n)[2:]
print(o.zfill(10))