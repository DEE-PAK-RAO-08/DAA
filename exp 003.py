nums = [1, 2, 1]
s = 0
for i in range(len(nums)):
    for j in range(i, len(nums)):
        s += len(set(nums[i:j+1]))**2
print(s)
