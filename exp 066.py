def q(a):
    if not a: return []
    p = a[0]
    return q([x for x in a[1:] if x < p]) + [p] + q([x for x in a[1:] if x >= p])
print(q([10,16,8,12,15,6,3,9,5]))
