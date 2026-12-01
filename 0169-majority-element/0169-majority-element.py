class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        freq = n // 2
        res = {}
        major_element = 0

        for i in range(n): 
            res[nums[i]] = res.get(nums[i], 0) + 1
            
            if res[nums[i]] > freq: 
                major_element = nums[i]

        return major_element
        