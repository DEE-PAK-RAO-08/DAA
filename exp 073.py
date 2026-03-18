def select(a, k):
    if len(a) <= 5: return sorted(a)[k-1]
    m = [sorted(a[i:i+5])[len(a[i:i+5])//2] for i in range(0, len(a), 5)]
    p = select(m, len(m)//2 + 1)
    L, M, R = [x for x in a if x < p], [x for x in a if x == p], [x for x in a if x > p]
    if k <= len(L): return select(L, k)
    return p if k <= len(L) + len(M) else select(R, k - len(L) - len(M))
print(select([23, 17, 31, 44, 55, 21, 20, 18, 19, 27], 5))
