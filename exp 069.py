a, k = [3,9,14,19,25,31,42,47,53], 31
l, r = 0, len(a)-1
while l <= r:
    m = (l+r)//2
    print(f"L:{l} R:{r} Mid:{m} Val:{a[m]}")
    if a[m] == k: break
    if a[m] < k: l = m + 1
    else: r = m - 1
