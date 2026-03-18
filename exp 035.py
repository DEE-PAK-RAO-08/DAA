st, et, pr = [1,2,3,3], [3,4,5,6], [50,10,40,70]
j = sorted(zip(st, et, pr), key=lambda x: x[1])
dp = [(0, 0)]
for s, e, p in j:
    i = next((x for x in reversed(dp) if x[0] <= s), (0,0))
    if i[1] + p > dp[-1][1]: dp.append((e, i[1] + p))
print(dp[-1][1])
