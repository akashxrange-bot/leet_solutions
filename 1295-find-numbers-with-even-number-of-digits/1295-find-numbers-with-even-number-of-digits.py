class Solution(object):
    def findNumbers(self, nums):
        n=len(nums)
        count =0
        for i in range(n):
            no=len(str(nums[i]))
            if no % 2 ==0:
                count+=1
        return count       