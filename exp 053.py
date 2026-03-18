s = [[5,9,3],[6,8,4],[7,6,5]]
t = [[0,2,3],[2,0,4],[3,4,0]]
dp = [s[i][0] for i in range(3)]
for j in range(1, 3):
    dp = [s[i][j] + min(dp[k] + t[k][i] for k in range(3)) for i in range(3)]
print(min(dp))
