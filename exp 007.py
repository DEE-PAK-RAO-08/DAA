nums = [3, 7, 3, 5, 2, 5, 9, 2]
res = []
[res.append(x) for x in nums if x not in res]
print(res)
