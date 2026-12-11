class Solution:
    def maxSubArray(self, nums):
        total = maximum = nums[0]
        for i in nums[1:]:
            total = max(i, total+i)
            maximum = max(maximum, total)
        return maximum