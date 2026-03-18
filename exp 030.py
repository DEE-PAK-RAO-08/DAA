from itertools import permutations
m = [[3, 10, 7], [8, 5, 12], [4, 6, 9]]
n = len(m)
bp = min(permutations(range(n)), key=lambda p: sum(m[i][p[i]] for i in range(n)))
print(f"Optimal Assignment: {[(i+1, bp[i]+1) for i in range(n)]}\nTotal Cost: {sum(m[i][bp[i]] for i in range(n))}")
