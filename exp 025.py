w = ["mass","as","hero","superhero"]
print([s for i, s in enumerate(w) if any(s in x for j, x in enumerate(w) if i != j)])
