class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        n = len(people)
        left = 0
        right = n-1
        boat = 0

        people = sorted(people)
        while left <= right: 
            weight = people[left] + people[right]
            if weight <= limit: 
                left += 1
                right -= 1

            else: 
                right -= 1

            boat += 1
            
        return boat
        