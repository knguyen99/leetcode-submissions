class Solution:
    def shoppingOffers(self, price: list[int], special: list[list[int]], needs: list[int]) -> int:
        memo = {}

        def helper(price, special, needs):
            if needs in memo:
                return memo[needs]
            curr = sum(price[i] * needs[i] for i in range(len(needs)))
            for s in special:
                builder = list(needs)
                for i in range(len(s) - 1):
                    builder[i] -= s[i]
                    if builder[i] < 0:
                        break
                else:
                    curr = min(curr, s[-1] + helper(price, special, tuple(builder)))
            memo[needs] = curr
            return curr
        
        return helper(price,special,tuple(needs))