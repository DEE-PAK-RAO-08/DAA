s, d = "ilikesamsung", {"i","like","sam","sung","samsung","mobile","ice","cream","man","go","mango"}
dp = [True] + [False]*len(s)
for i in range(1, len(s)+1):
    dp[i] = any(dp[j] and s[j:i] in d for j in range(i))
print("Yes" if dp[-1] else "No")
