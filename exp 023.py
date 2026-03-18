n = [1, 2, 1, 3, 5, 6, 4]
l, r = 0, len(n) - 1
while l < r:
    m = (l + r) // 2
    if n[m] < n[m+1]: l = m + 1
    else: r = m
print(l)
