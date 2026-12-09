class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        ans = 0
        odd_count = 0
        even_count = 1
        prefix = 0
        mod = (10 ** 9 + 7)
        for num in arr:
            prefix += num
            if prefix % 2 == 0:
                ans += odd_count
                even_count += 1
            else:
                ans += even_count
                odd_count += 1
            ans %= mod
        return ans % mod