import math

def get_h(a, b):
    return math.sqrt(a**2 + b**2)

a1, b1 = 3, 4
a2, b2 = 5, 12

h1 = get_h(a1, b1)
h2 = get_h(a2, b2)

if h1 > h2:
    print(h1, ">", h2)
elif h2 > h1:
    print(h2, ">", h1)
else:
    print("equal")

s = "python is cool"
w = s.split()
res = []
for x in w:
    res.append("".join(sorted(x)))
print(" ".join(res))