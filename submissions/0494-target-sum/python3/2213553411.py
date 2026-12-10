from collections import defaultdict
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        
        curr_sum = defaultdict(int)
        curr_sum[0] = 1

        for num in nums:
            next_sum = defaultdict(int)
            
            for prev_sum in curr_sum:
                next_sum[prev_sum + num] += curr_sum[prev_sum]
                next_sum[prev_sum - num] += curr_sum[prev_sum]
            curr_sum = next_sum
        return curr_sum[target]
