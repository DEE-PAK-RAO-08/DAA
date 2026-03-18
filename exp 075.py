def g(a):
    r = {0}
    for x in a: r |= {y+x for y in r}
    return r
E, S = [1, 3, 9, 2, 7, 12], 15
L, R = g(E[:3]), g(E[3:])
print(any(S-x in R for x in L))
