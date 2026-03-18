E, x = [2, 3, 4, 5], 3
res = [[]]
for val in E: res += [curr + [val] for curr in res]
print([s for s in res if x in s])
