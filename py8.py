def chk(n):
    s = str(n)
    for d in s:
        if d == '0' or n % int(d) != 0:
            return False
    return True

n_m = int(input())
for i in range(1, n_m + 1):
    if chk(i):
        print(i, end=" ")
print()

def swp(arr):
    arr[0], arr[-1] = arr[-1], arr[0]

m_l = int(input())
a_r = []
for _ in range(m_l):
    a_r.append(int(input()))

print(a_r)
swp(a_r)
print(a_r)