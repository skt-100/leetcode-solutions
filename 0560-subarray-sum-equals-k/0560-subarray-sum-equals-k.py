class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefix_nums = []
        cum = 0
        count = 0
        freq = {0: 1}

        for i in range(n):
            cum += nums[i]
            prefix_nums.append(cum)
            count += freq.get(cum - k, 0)
            freq[cum] = freq.get(cum, 0) + 1

        return count