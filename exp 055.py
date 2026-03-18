from itertools import permutations
d = {(0,1):10,(0,2):15,(0,3):20,(0,4):25,(1,2):35,(1,3):25,(1,4):30,(2,3):30,(2,4):20,(3,4):15}
m = lambda u,v: d.get(tuple(sorted((u,v))), 0)
p = min(permutations(range(5)), key=lambda x: sum(m(x[i],x[i+1]) for i in range(4))+m(x[4],x[0]))
print(f"Path: {p}, Dist: {sum(m(p[i],p[i+1]) for i in range(4))+m(p[4],p[0])}")
