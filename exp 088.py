n, r = 6, list("ABCDEF")
e = [('A','B',1),('A','C',5),('B','C',2),('B','D',1),('C','E',3),('D','E',1),('D','F',6),('E','F',2)]
def f(el):
    d = {i:{j:0 if i==j else 1e9 for j in r} for i in r}
    for u,v,w in el: d[u][v] = d[v][u] = w
    for k in r:
        for i in r:
            for j in r: d[i][j] = min(d[i][j], d[i][k]+d[k][j])
    return d['A']['F']
print(f(e), f([x for x in e if not (x[0]=='B' and x[1]=='D')]))
