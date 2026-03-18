w, v, c = [2, 3, 1], [4, 5, 3], 4
n = len(w)
best_v, best_s = 0, []
for i in range(2**n):
    s = [j for j in range(n) if (i >> j) & 1]
    tw, tv = sum(w[j] for j in s), sum(v[j] for j in s)
    if tw <= c and tv > best_v: best_v, best_s = tv, s
print(f"Optimal Selection: {best_s}\nTotal Value: {best_v}")
