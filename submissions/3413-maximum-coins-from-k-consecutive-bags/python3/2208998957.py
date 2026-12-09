from collections import deque
class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        coins.sort()

        total = 0
    
        window = 0
        j = 0        
        for i, (start, end, val) in enumerate(coins):
            window += (end - start + 1) * val

            while end - k + 1 > coins[j][1]:
                if coins[j][0] + k - 1 >= start:
                    total = max(total, window - (end - coins[j][0] - k + 1) * val)
                window -= (coins[j][1] - coins[j][0] + 1) * coins[j][2]
                j += 1
            
            if coins[j][0] + k - 1 >= end:
                total = max(total, window)
            else:
                total = max(total, window - (end - k + 1  - coins[j][0]) * coins[j][2])
                if coins[j][0] + k - 1 >= start:
                    total = max(total, window - (end - k + 1 - coins[j][0]) * val)
        return total