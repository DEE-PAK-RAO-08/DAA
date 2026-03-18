a, k, c = [5,10,15,20,25,30,35,40,45], 20, 0
l, r, p = 0, len(a)-1, -1
while l <= r:
    c += 1; m = (l+r)//2
    if a[m] == k: p = m; break
    if a[m] < k: l = m + 1
    else: r = m - 1
print(f"Index: {p}, Comparisons: {c}")
