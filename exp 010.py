def q(a):
    if len(a) <= 1: return a
    p = a[len(a)//2]
    return q([x for x in a if x < p]) + [x for x in a if x == p] + q([x for x in a if x > p])
print(q([5, 2, 3, 1]))
