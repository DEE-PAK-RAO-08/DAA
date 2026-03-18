n = 4
def s(r, c, d1, d2):
    if r == n: return [[]]
    res = []
    for i in range(n):
        if i not in c and r+i not in d1 and r-i not in d2:
            for sol in s(r+1, c|{i}, d1|{r+i}, d2|{r-i}): res.append(["."*i+"Q"+"."*(n-i-1)] + sol)
    return res
[print("\n".join(x)+"\n") for x in s(0, set(), set(), set())]
