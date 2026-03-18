n, e, p, s, t = 3, [[0,1],[1,2],[0,2]], [0.5,0.5,0.2], 0, 2
adj = [[] for _ in range(n)]
for i, (u, v) in enumerate(e): adj[u].append((v, p[i])); adj[v].append((u, p[i]))
d = [0.0]*n; d[s] = 1.0
for _ in range(n):
    for u in range(n):
        for v, prob in adj[u]: d[v] = max(d[v], d[u] * prob)
print(f"{d[t]:.5f}")
