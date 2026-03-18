def q(a):
    if len(a) < 2: return a
    p = a[len(a)//2]
    return q([x for x in a if x < p]) + [x for x in a if x == p] + q([x for x in a if x > p])
print(q([19,72,35,46,58,91,22,31]))
