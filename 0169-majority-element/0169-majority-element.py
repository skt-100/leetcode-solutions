class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        freq = n // 2
        res = {}

        for i in range(n): 
            res[nums[i]] = res.get(nums[i], 0) + 1

            if res[nums[i]] > freq: 
                return nums[i]