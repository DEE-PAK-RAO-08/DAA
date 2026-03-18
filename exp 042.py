n, e = 4, sorted([(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)], key=lambda x: x[2])
p = list(range(n))
def f(i): return i if p[i] == i else f(p[i])
m, t = [], 0
for u, v, w in e:
    ru, rv = f(u), f(v)
    if ru != rv: p[ru]=rv; m.append((u,v,w)); t += w
print(f"MST: {m}, Weight: {t}")
