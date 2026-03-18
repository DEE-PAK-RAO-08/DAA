w = ["apple"]
p, s = "a", "e"
res = max([i for i, x in enumerate(w) if x.startswith(p) and x.endswith(s)], default=-1)
print(res)
