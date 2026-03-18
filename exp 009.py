arr, k = [3, 4, 6, 8, 9, 10, 30], 10
l, r, p = 0, len(arr)-1, -1
while l <= r:
    m = (l+r)//2
    if arr[m] == k: p = m; break
    if arr[m] < k: l = m + 1
    else: r = m - 1
print(f"Element {k} found at position {p}" if p != -1 else f"Element {k} not found")
