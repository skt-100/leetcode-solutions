class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        n = len(nums)
        seen = set()
        left = 0

        for right in range(n):
            if right - left > k:
                seen.remove(nums[left])
                left += 1

            if nums[right] in seen: 
                return True

            seen.add(nums[right])
        
        return False
                
