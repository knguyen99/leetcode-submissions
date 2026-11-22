class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        ans = 0
        start = 0
        for end, letter in enumerate(s):
            while letter in window:
                window.remove(s[start])
                start += 1
            ans = max(ans, end - start + 1)
            window.add(letter)
        return ans