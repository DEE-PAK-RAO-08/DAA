def k(x, y):
    if x < 10 or y < 10: return x*y
    n = max(len(str(x)), len(str(y)))//2
    a, b = divmod(x, 10**n); c, d = divmod(y, 10**n)
    ac, bd = k(a, c), k(b, d)
    adbc = k(a+b, c+d) - ac - bd
    return ac * 10**(2*n) + adbc * 10**n + bd
print(k(1234, 5678))
