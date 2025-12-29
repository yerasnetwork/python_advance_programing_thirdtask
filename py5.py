import math

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def sub(a, b, c, d):
    n = a * d - c * b
    m = b * d
    g = abs(gcd(n, m))
    print(n // g, "/", m // g)

sub(3, 4, 1, 2)

n = int(input())
for i in range(1, n + 1):
    if n % i == 0:
        print(i, end=" ")