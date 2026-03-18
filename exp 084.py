c, t = sorted([10,1,2,7,6,1,5]), 8
def s(i, cur, res):
    if sum(cur) == t: res.append(cur); return
    for j in range(i, len(c)):
        if j > i and c[j] == c[j-1]: continue
        if sum(cur) + c[j] > t: break
        s(j + 1, cur + [c[j]], res)
r = []; s(0, [], r); print(r)
