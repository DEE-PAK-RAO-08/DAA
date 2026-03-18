s, m, l, st = "abcabcbb", 0, 0, {}
for i, c in enumerate(s):
    if c in st and st[c] >= l: l = st[c] + 1
    st[c] = i
    m = max(m, i - l + 1)
print(m)
