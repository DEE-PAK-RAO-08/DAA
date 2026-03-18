import heapq
c, f = ['a', 'b', 'c', 'd'], [5, 9, 12, 13]
q = [[w, [ch, ""]] for ch, w in zip(c, f)]
heapq.heapify(q)
while len(q) > 1:
    l, r = heapq.heappop(q), heapq.heappop(q)
    for p in l[1:]: p[1] = "0" + p[1]
    for p in r[1:]: p[1] = "1" + p[1]
    heapq.heappush(q, [l[0]+r[0]] + l[1:] + r[1:])
print([(x[0], x[1]) for x in sorted(q[0][1:])])
