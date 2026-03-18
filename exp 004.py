nums, k = [3, 1, 2, 2, 2, 1, 3], 2
ans = sum(1 for i in range(len(nums)) for j in range(i+1, len(nums)) if nums[i] == nums[j] and (i*j)%k == 0)
print(ans)
