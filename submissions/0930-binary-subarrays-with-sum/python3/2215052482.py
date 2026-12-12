from collections import defaultdict
class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        count = 0
        
        start = 0
        curr = 0
        pre = 0
        for end, num in enumerate(nums):
            curr += num

            while start < end and (curr > goal or nums[start] == 0):
                if nums[start] == 1:
                    pre = 0
                else:
                    pre += 1
                curr -= nums[start]
                start += 1
            
            if curr == goal:
                count += 1 + pre
        return count
