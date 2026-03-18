w, L = ["This", "is", "an", "example", "of", "text", "justification."], 16
r, c, l = [], [], 0
for x in w:
    if l + len(c) + len(x) > L:
        for i in range(L - l): c[i % (len(c) - 1 or 1)] += ' '
        r.append("".join(c)); c, l = [], 0
    c.append(x); l += len(x)
print(r + [" ".join(c).ljust(L)])
