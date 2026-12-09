class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:

        lo = 1
        hi = totalTrips * min(time)

        def helper(target):
            trips = 0
            for num in time:
                trips += (target // num)
            return trips >= totalTrips


        while lo < hi:
            mid = (lo + hi) // 2
            if not helper(mid):
                lo = mid + 1
            else:
                hi = mid
        return hi