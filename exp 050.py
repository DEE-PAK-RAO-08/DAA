w1, w2 = ["amazon","apple","facebook","google","leetcode"], ["e","o"]
from collections import Counter
m = Counter()
for b in w2:
    for char, count in Counter(b).items(): m[char] = max(m[char], count)
print([a for a in w1 if not m - Counter(a)])
