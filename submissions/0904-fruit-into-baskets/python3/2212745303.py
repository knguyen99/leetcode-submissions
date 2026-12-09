class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        basket = {}
        start = 0
        ans = 0
        for i, fruit in enumerate(fruits):                
            if fruit not in basket and len(basket) == 2:
                furthest_fruit = min(basket.values())
                basket.pop(fruits[furthest_fruit])
                start = furthest_fruit + 1
            basket[fruit] = i
            ans = max(ans, i - start + 1)
        return ans
            