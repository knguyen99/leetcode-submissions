class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        ans = []
        
        last_pos = {}
        for i in range(len(s)):
            last_pos[s[i]] = i
        
        start = 0
        end = 0
        
        for i,c in enumerate(s):
            end = max(end, last_pos[c])
            if i == end:
                ans.append(end - start + 1)
                start = end + 1
        return ans