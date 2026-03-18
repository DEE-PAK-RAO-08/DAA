from bisect import bisect_right
def g(a):
    r = {0}
    for x in a: r |= {y+x for y in r}
    return sorted(r)
a, t = [45, 34, 4, 12, 5, 2], 42
L, R = g(a[:3]), g(a[3:])
m = 0
for x in L:
    i = bisect_right(R, t-x)
    if i: m = max(m, x + R[i-1])
print(m)
