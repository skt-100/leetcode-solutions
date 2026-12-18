class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        left = 0
        right = (n-1)

        global_container = 0
        while left < right: 
            w = right - left
            h = min(height[left], height[right])
            local_container = w * h

            if local_container > global_container: 
                global_container = local_container
            
            if height[left] < height[right]: 
                left += 1
            else:
                right -= 1


        return global_container

        
