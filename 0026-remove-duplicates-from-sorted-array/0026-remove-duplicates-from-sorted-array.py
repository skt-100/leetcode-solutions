class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        read = 1
        write = 0

        while read < n and write < n: 
            if nums[read] != nums[write]: 
                nums[write+1] = nums[read]
                write += 1
            read += 1

        return (write + 1)       
                


        