w, c = [5, 10, 15, 20, 25, 30, 35], 50
b = []
for x in w:
    f = False
    for i in range(len(b)):
        if b[i] + x <= c: b[i] += x; f = True; break
    if not f: b.append(x)
print(len(b))
