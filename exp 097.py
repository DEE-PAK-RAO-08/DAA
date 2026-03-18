t, n, k = [[2,1,1],[2,3,1],[3,4,1]], 4, 2
d = [1e9]*(n+1); d[k] = 0
for _ in range(n):
    for u, v, w in t: d[v] = min(d[v], d[u] + w)
ans = max(d[1:])
print(ans if ans < 1e9 else -1)
