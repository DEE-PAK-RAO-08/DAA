n = [1,2,3,1,1,3]
print(sum(n[i+1:].count(n[i]) for i in range(len(n))))
