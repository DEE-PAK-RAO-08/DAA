A, B, C, D = [1, 2], [-2, -1], [-1, 2], [0, 2]
from collections import Counter
m = Counter(a+b for a in A for b in B)
print(sum(m[-(c+d)] for c in C for d in D))
