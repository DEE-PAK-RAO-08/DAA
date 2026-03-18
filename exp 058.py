s, d = "leetcode", ["leet","code"]
dp = [True] + [False]*len(s)
for i in range(1, len(s)+1):
    dp[i] = any(dp[j] and s[j:i] in d for j in range(i))
print(dp[-1])
