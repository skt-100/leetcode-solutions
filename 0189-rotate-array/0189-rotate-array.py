class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)

        if k > n: 
            k = k % n

        left = 0 
        right = n - 1
        while  left < right: 
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

        ll = 0
        lr = k-1
        while ll < lr: 
            nums[ll], nums[lr] = nums[lr], nums[ll]
            ll += 1
            lr -= 1

        rl = k 
        rr = n - 1
        while rl < rr: 
            nums[rl], nums[rr] = nums[rr], nums[rl]
            rl += 1
            rr -= 1





        