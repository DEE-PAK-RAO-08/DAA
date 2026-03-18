from itertools import permutations
m = [[0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0]]
print(min(sum(m[p[i]][p[i+1]] for i in range(3)) + m[p[3]][p[0]] for p in permutations(range(4))))
