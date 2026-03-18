c, t = [2,3,6,7], 7
def s(i, cur, res):
    if sum(cur) == t: res.append(cur[:]); return
    if sum(cur) > t or i == len(c): return
    s(i, cur + [c[i]], res)
    s(i + 1, cur, res)
r = []; s(0, [], r); print(r)
