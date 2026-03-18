sides, dice, target = 6, 2, 7
dp = [1] + [0]*target
for _ in range(dice):
    new = [0]*(target+1)
    for i in range(1, target+1):
        for s in range(1, sides+1):
            if i >= s: new[i] += dp[i-s]
    dp = new
print(dp[target])
