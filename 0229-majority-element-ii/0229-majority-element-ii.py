class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = {}
        candidates = []

        for num in nums: 
            if num in result: 
                result[num] += 1
            else: 
                result[num] = 1

            if result[num] > n//3 and num not in candidates: 
                candidates.append(num)
 

        return candidates
        

        