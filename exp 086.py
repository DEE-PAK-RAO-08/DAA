from itertools import permutations
n = [1,1,2]
print([list(p) for p in set(permutations(n))])
