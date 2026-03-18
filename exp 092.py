g = [[2,5],[3],[0,4,5],[1,4,5],[2,3],[0,2,3]]
m = {}
def s(ms, ct, t):
    if ms == 0: return 1
    if ms == ct or t > 100: return 2
    if (ms, ct, t%2) in m: return m[(ms, ct, t%2)]
    res = []
    if t%2 == 0: res = [s(nxt, ct, t+1) for nxt in g[ms]]
    else: res = [s(ms, nxt, t+1) for nxt in g[ct] if nxt != 0]
    m[(ms, ct, t%2)] = 1 if 1 in res else (0 if 0 in res else 2)
    return m[(ms, ct, t%2)]
print(s(1, 2, 0))
