a, k = [2, 3, 4, 7, 11], 5
l, r = 0, len(a)-1
while l <= r:
    m = (l + r) // 2
    if a[m] - (m+1) < k: l = m + 1
    else: r = m - 1
print(l + k)
