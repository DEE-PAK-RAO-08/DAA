n, t = [1,1,1,1,1], 3
d = {0: 1}
for x in n:
    nxt = {}
    for s, c in d.items():
        nxt[s+x] = nxt.get(s+x, 0) + c
        nxt[s-x] = nxt.get(s-x, 0) + c
    d = nxt
print(d.get(t, 0))
