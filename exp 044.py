n, e = 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
adj = [[] for _ in range(n)]
for u, v in e: adj[u].append(v); adj[v].append(u)
res = [-1] * n
for u in range(n):
    used = {res[v] for v in adj[u] if res[v] != -1}
    res[u] = next(c for c in range(n) if c not in used)
print(f"Colors: {res}, Min Colors: {max(res)+1}")
