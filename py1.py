import math

def ar_c(r): return 3.14 * r * r
def ar_r(a, b): return a * b
def ar_t(b, h): return 0.5 * b * h

def p_a(arr):
    s = sum(arr)
    m = s / len(arr)
    print(s, m)

print(ar_c(5))
print(ar_r(4, 6))
print(ar_t(3, 8))

a1 = [1, 2, 3, 4, 5]
a2 = [10, 20, 30]
a3 = [5, 5, 5, 5]

p_a(a1)
p_a(a2)
p_a(a3)