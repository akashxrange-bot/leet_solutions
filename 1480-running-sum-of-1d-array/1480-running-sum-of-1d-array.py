class Solution(object):
    def runningSum(self, nums):
        new = []
        total = 0
        for i in range(len(nums)):
            total += nums[i]
            new.append(total)
        return new