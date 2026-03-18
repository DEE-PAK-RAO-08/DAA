n, g, s = 5, [[0,10,3,1e9,1e9],[1e9,0,1,2,1e9],[1e9,4,0,8,2],[1e9,1e9,1e9,0,7],[1e9,1e9,1e9,9,0]], 0
d, v = [1e9]*n, [0]*n
d[s] = 0
for _ in range(n):
    u = min((i for i in range(n) if not v[i]), key=lambda x: d[x])
    v[u] = 1
    for j in range(n): d[j] = min(d[j], d[u] + g[u][j])
print(d)
