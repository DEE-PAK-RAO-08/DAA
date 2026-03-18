b = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
R, C = len(b), len(b[0])
n = [[sum(b[r+i][c+j] for i in (-1,0,1) for j in (-1,0,1) if (i or j) and 0<=r+i<R and 0<=c+j<C) for c in range(C)] for r in range(R)]
r = [[1 if (b[i][j] and 2<=n[i][j]<=3) or (not b[i][j] and n[i][j]==3) else 0 for j in range(C)] for i in range(R)]
print(r)
