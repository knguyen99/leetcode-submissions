class Solution:
    def minCost(self, nums: list[int]) -> int:
        ans = float("inf")
        prev = None
        count = 0
        for i, num in enumerate(nums):
            if num == prev:
                count += 1
            else:
                count = 1
            if count > 1 or 0 < i < len(nums) - 1:
                ans = min(ans, (len(nums) - count) * num)
            prev = num
        return ans