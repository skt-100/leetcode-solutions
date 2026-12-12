class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        nums = set(nums)
        n     = len(nums)
        count = 1

        for i in range(n+1):
            if count not in nums: 
                return count
            else: 
                count += 1
            
            
        