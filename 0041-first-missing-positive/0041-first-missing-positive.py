class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n     = len(nums)

        # Cyclic Sort
        i = 0
        while i < n: # Swap
            correctIdx = nums[i] - 1

            if 1 <= nums[i] <= n and nums[i] != nums[correctIdx]: 
                nums[i], nums[correctIdx] = nums[correctIdx], nums[i]
            else: 
                i += 1

        for i in range(n): # Check
            if nums[i] != i+1:
                return i+1

        return n+1
