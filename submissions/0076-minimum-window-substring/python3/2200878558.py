from collections import defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        target =  defaultdict(int)
        for letter in t:
            target[letter] += 1
        
        curr_count = 0
        target_count = len(target)
        window = defaultdict(int)
        ret = (float("inf"), None)
        start = 0

        for end in range(len(s)):
            if s[end] in target:
                window[s[end]] += 1
            
                if window[s[end]] == target[s[end]]:
                    curr_count += 1
            
            while start <= end and curr_count == target_count:
                if end - start + 1 < ret[0]:
                    ret = (end - start + 1, start)
                if s[start] in window:
                    window[s[start]] -= 1
                    if window[s[start]] < target[s[start]]:
                        curr_count -= 1
                start += 1
                
        if ret[1] == None:
            return ""
        return s[ret[1]:ret[0]+ret[1]]

