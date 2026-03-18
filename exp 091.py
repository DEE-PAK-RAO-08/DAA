f = [4, 2, 6, 3]; n = len(f)
dp = [[0]*(n+1) for _ in range(n+1)]
for l in range(1, n+1):
    for i in range(n-l+1):
        j = i+l
        dp[i][j] = min(dp[i][k] + dp[k+1][j] for k in range(i, j)) + sum(f[i:j])
print(dp[0][n])
