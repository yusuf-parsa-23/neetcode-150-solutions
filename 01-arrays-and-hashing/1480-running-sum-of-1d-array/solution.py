class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        res = [0]*len(nums)
        prefix = nums[0]

        for i in range(len(nums)-1):
            res[i] = prefix
            prefix += nums[i+1]
        res[len(nums)-1] = prefix
        
        return res
