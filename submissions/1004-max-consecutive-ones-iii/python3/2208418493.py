class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l = 0
        window = 0
        ans = 0 
        for r in range(len(nums)):
            if nums[r] == 0:
                window += 1
            
            while l <= r and window > k:
                if nums[l] == 0:
                    window -= 1
                l += 1
            
            ans = max(ans, r - l + 1)
        return ans