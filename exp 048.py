def get_subsets(s):
    res = [[]]
    for x in sorted(s): res += [curr + [x] for curr in res]
    return sorted(res, key=len)
print(get_subsets([1, 2, 3]))
