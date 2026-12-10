class Solution:
    def arrayChange(self, nums, operations):
        pos = [0] * 1000001
        for i, v in enumerate(nums):
            pos[v] = i
        for old, new in operations:
            i = pos[old]
            nums[i] = new
            pos[new] = i
        return nums
