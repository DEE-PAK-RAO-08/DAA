c, t = sorted([1,4,10]), 19
r, a, i = 0, 0, 0
while r < t:
    if i < len(c) and c[i] <= r + 1: r += c[i]; i += 1
    else: r += r + 1; a += 1
print(a)
