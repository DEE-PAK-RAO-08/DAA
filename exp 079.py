n, obs = 5, [(2, 2), (4, 4)]
def s(r, q):
    if r == n: return [q]
    for c in range(n):
        if (r,c) not in obs and all(c!=qc and r-ic!=abs(c-qc) for ic,qc in enumerate(q)):
            res = s(r+1, q+[c])
            if res: return res
print(s(0, []))
