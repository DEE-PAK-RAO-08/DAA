e = {'C':{'A':2},'A':{'B':4},'B':{'C':1},'B':{'E':6},'E':{'A':1},'A':{'D':5},'D':{'E':2},'E':{'D':4},'D':{'C':1},'C':{'D':3}}
d = {i:{j:0 if i==j else 1e9 for j in 'ABCDE'} for i in 'ABCDE'}
for u in e:
    for v,w in e[u].items(): d[u][v] = w
for k in d:
    for i in d:
        for j in d: d[i][j] = min(d[i][j], d[i][k]+d[k][j])
print(d['E']['C'])
