def m(a):
    if len(a) < 2: return a
    mid = len(a)//2
    L, R = m(a[:mid]), m(a[mid:])
    return sorted(L+R)
print(m([31,23,35,27,11,21,15,28]))
