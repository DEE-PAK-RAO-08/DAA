n, e = 4, [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]
def g(el):
    s = sorted(el, key=lambda x: x[2]); p = list(range(n)); m, t = [], 0
    def f(i): return i if p[i] == i else f(p[i])
    for u, v, w in s:
        ru, rv = f(u), f(v)
        if ru != rv: p[ru]=rv; m.append((u,v,w)); t += w
    return sorted(m), t if len(m) == n-1 else 1e9
m1, t1 = g(e)
u = all(g(e[:i]+e[i+1:])[1] > t1 for i in range(len(e)))
print(f"Is unique? {u}")
