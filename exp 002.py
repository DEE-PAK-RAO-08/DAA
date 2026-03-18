nums1, nums2 = [4, 3, 2, 3, 1], [2, 2, 5, 2, 3, 6]
s1, s2 = set(nums1), set(nums2)
print([sum(1 for x in nums1 if x in s2), sum(1 for x in nums2 if x in s1)])
