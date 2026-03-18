P = [(10,0),(11,5),(5,3),(9,3.5),(15,3),(12.5,7),(6,6.5),(7.5,4.5)]
H = []
for a in P:
    for b in P:
        if a == b: continue
        if all((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) >= -1e-9 for c in P):
            if a not in H: H.append(a)
            if b not in H: H.append(b)
print(H)
