import math

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def s61(a, b):
    g = gcd(a, b)
    l = (a * b) // g
    print(g, l)

s61(12, 18)

def ar_t(a, b, c):
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))

a, b, c, d, dg = 3, 4, 5, 6, 5
res = ar_t(a, b, dg) + ar_t(c, d, dg)
print(res)