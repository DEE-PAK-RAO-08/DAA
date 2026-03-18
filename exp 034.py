j, k = sorted([1,2,4,7,8], reverse=True), 2
w = [0]*k
def s(i):
    if i == len(j): return max(w)
    r = float('inf')
    for l in range(k):
        w[l] += j[i]; r = min(r, s(i+1)); w[l] -= j[i]
        if w[l] == 0: break
    return r
print(s(0))
