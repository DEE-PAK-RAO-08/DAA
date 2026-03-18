from itertools import permutations
n, e = 5, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (2, 4), (4, 0)]
adj = [[0]*n for _ in range(n)]
for u, v in e: adj[u][v] = adj[v][u] = 1
def solve():
    for p in permutations(range(n)):
        if all(adj[p[i]][p[(i+1)%n]] for i in range(n)): return True
    return False
print(solve())
