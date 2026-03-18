m, n, N, r, c = 2, 2, 2, 0, 0
dp, ans = {(r, c): 1}, 0
for _ in range(N):
    nxt = {}
    for (i, j), count in dp.items():
        for x, y in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
            if 0 <= x < m and 0 <= y < n: nxt[(x, y)] = nxt.get((x, y), 0) + count
            else: ans += count
    dp = nxt
print(ans % (10**9 + 7))
