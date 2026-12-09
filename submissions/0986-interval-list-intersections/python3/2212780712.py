class Solution:
    def intervalIntersection(self, firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:
        ret = []
        
        p1 = 0
        p2 = 0

        while p1 < len(firstList) and p2 < len(secondList):
            a1,a2 = firstList[p1]
            b1,b2 = secondList[p2]

            if b1 <= a2 and a1 <= b2:
                ret.append([max(a1, b1), min(a2, b2)])

            if a2 < b2:
                p1 += 1
            else:
                p2 += 1
        return ret