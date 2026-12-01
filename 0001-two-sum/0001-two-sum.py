class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        prev_map = {}

        for i in range(n): 
            x = target - nums[i]
            if x in prev_map: 
                return [prev_map[x], i]
            else: 
                prev_map[nums[i]] = i 
        