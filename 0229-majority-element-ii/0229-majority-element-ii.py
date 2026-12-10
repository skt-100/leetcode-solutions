class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n          = len(nums)
        candidate1 = 0
        candidate2 = 0
        count1     = 0
        count2     = 0

        for i in range(n): 
            if nums[i] == candidate1: 
                count1 += 1
            elif nums[i] == candidate2: 
                count2 += 1
            elif count1 == 0: 
                candidate1 = nums[i]
                count1     = 1
            elif count2 == 0: 
                candidate2 = nums[i]
                count2     = 1
            else: 
                count1 -= 1
                count2 -= 1


        count1 = 0
        count2 = 0
        for i in range(n):
            if nums[i] == candidate1: 
                count1 += 1
            elif nums[i] == candidate2: 
                count2 += 1
            
        result = []
        limit = n // 3
        if count1 > limit: 
            result.append(candidate1)
        if count2 > limit: 
            result.append(candidate2)

        return result





        

        