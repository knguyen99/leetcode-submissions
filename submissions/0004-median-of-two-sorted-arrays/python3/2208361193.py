import heapq
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums2) < len(nums1):
            nums1, nums2 = nums2, nums1
        tlen = len(nums1) + len(nums2)
        even = tlen % 2 == 0
        l, r = 0, len(nums1)

        while l <= r:
            l1 = ( l + r ) // 2
            l2 = ( (tlen  + 1 )// 2) - l1

            min_1 = nums1[l1 - 1] if l1 != 0 else float("-inf")
            min_2 = nums2[l2 - 1] if l2 != 0 else float("-inf")
            minP = max(min_1, min_2)

            max_1 = nums1[l1] if l1 < len(nums1) else float("inf")
            max_2 = nums2[l2] if l2 < len(nums2) else float("inf")
            maxP = min(max_1, max_2)

            if minP <= maxP:
                if even:
                    return (minP + maxP) / 2.0
                else:
                    return minP
            elif min_1 > max_2:
                r = l1 - 1
            else:
                l = l1 + 1


