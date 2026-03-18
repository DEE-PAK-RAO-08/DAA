c = 0
def m(a):
    global c
    if len(a) < 2: return a
    mid = len(a)//2
    L, R = m(a[:mid]), m(a[mid:]); i = j = 0; r = []
    while i < len(L) and j < len(R):
        c += 1; 
        if L[i] < R[j]: r.append(L[i]); i += 1
        else: r.append(R[j]); j += 1
    return r + L[i:] + R[j:]
print(m([12,4,78,23,45,67,89,1]), f"Comparisons: {c}")
