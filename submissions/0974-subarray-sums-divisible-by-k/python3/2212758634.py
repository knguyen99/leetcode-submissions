class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        mod = [0] * k
        mod[0] = 1
        curr = 0
        res = 0
        for num in nums:
            curr = (((curr + num) % k) + k) % k
            res += mod[curr]
            mod[curr] += 1
        return res