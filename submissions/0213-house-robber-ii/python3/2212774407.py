class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) <= 2:
            return max(nums)
        
        def helper(nums):
            robbed = 0
            didnt_rob = 0
            for num in nums:
                old = max(robbed, didnt_rob)
                robbed = didnt_rob + num
                didnt_rob = old
            return max(robbed, didnt_rob)
        return max(helper(nums[1:]), helper(nums[:-1]))

        