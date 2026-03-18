p, k = [[1,3],[-2,2],[5,8],[0,1]], 2
print(sorted(p, key=lambda x: x[0]**2 + x[1]**2)[:k])
