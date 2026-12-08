class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        duplicate = [0]*len(nums)

        for i in range(len(nums)):
            duplicate[i] = nums[i]
        
        ans = [0]*(len(nums)*2)

        for i,val in enumerate(nums):
            ans[i] = val
        
        count = 0
        for i in range(len(nums), len(ans)):
            ans[i] = duplicate[count]
            count += 1
        
        return ans
