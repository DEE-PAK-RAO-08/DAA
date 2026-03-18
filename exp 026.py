p = [(1, 2), (4, 5), (7, 8), (3, 1)]
dist = lambda a, b: ((a[0]-b[0])**2 + (a[1]-b[1])**2)**0.5
res = min(((p[i], p[j], dist(p[i], p[j])) for i in range(len(p)) for j in range(i+1, len(p))), key=lambda x: x[2])
print(f"Closest pair: {res[0]} - {res[1]} Minimum distance: {res[2]}")
