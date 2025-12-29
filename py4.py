def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def div(a, b, c, d):
    n = a * d
    m = b * c
    g = gcd(n, m)
    print(n // g, "/", m // g)

div(1, 2, 3, 4)

def chk(px, py, cx, cy, r):
    d = (px - cx)**2 + (py - cy)**2
    if d < r**2: return 1
    return 0

p1, p2 = 1, 1
f1, f2 = 10, 10
l1, l2 = 2, 2
cx, cy, r = 0, 0, 5

cnt = chk(p1, p2, cx, cy, r) + chk(f1, f2, cx, cy, r) + chk(l1, l2, cx, cy, r)
print(cnt)