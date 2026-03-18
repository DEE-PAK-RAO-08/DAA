P = [(1, 1), (4, 6), (8, 1), (0, 0), (3, 3)]
H = []
for a in P:
    for b in P:
        if a == b: continue
        if all((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) >= -1e-9 for c in P):
            if a not in H: H.append(a)
            if b not in H: H.append(b)
print(f"Convex Hull: {H}")
