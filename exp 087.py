n, e, t = 4, [[0,1,3],[1,2,1],[1,3,4],[2,3,1]], 4
d = [[0 if i==j else 1e9 for j in range(n)] for i in range(n)]
for u,v,w in e: d[u][v] = d[v][u] = w
for k in range(n):
    for i in range(n):
        for j in range(n): d[i][j] = min(d[i][j], d[i][k]+d[k][j])
print(max([i for i in range(n)], key=lambda x: (sum(1 for j in range(n) if d[x][j] <= t), x)))
