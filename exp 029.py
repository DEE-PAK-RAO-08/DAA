from itertools import permutations
c = [(1, 2), (4, 5), (7, 1), (3, 6)]
d = lambda a, b: ((a[0]-b[0])**2 + (a[1]-b[1])**2)**0.5
td = lambda p: sum(d(p[i], p[i+1]) for i in range(len(p)-1)) + d(p[-1], p[0])
bp = min(permutations(c), key=td)
print(f"Shortest Distance: {td(bp)}\nShortest Path: {list(bp) + [bp[0]]}")
