p, r, g = 2, 1, 1
dp = [[0]*102 for _ in range(102)]
dp[0][0] = p
for i in range(r + 1):
    for j in range(i + 1):
        q = (dp[i][j] - 1.0) / 2.0
        if q > 0: dp[i+1][j] += q; dp[i+1][j+1] += q
print(f"{min(1.0, dp[r][g]):.5f}")
