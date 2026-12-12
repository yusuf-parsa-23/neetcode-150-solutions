class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        nums.sort()
        result = []

        for i in range(n-2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i-1]:
                continue
            
            target = -nums[i]
            left = i+1
            right = n-1

            while left < right:
                pair_sum = nums[left] + nums[right]

                if pair_sum < target:
                    left += 1
                elif pair_sum > target:
                    right -= 1
                else:
                    result.append([nums[i],nums[left], nums[right]])
                    
                    left += 1
                    
                    while left < right and nums[left] == nums[left-1]:
                        left += 1
                
        return result
