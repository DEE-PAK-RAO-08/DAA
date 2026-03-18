nums = [1, 2, 3, 1]
def r(h):
    p, c = 0, 0
    for x in h: p, c = c, max(c, p + x)
    return c
print(max(r(nums[:-1]), r(nums[1:])) if len(nums) > 1 else (nums[0] if nums else 0))
