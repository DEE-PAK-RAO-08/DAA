w, c = sorted([10, 20, 30, 40, 50], reverse=True), 60
t = 0
for x in w:
    if t + x <= c: t += x
print(t)
