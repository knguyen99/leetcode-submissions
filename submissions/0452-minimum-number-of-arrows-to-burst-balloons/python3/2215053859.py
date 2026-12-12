class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key = lambda x: x[1])
        prev = None
        count = 0

        for a,b in points:
            if prev == None or a > prev:
                count += 1
                prev = b
        return count
