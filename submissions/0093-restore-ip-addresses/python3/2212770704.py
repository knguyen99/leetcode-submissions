class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        ret = []

        def valid(val):
            if len(val) > 1 and val[0] == "0":
                return False
            return int(val) <= 255

        def backtrack(i, curr):
            if i == len(s):
                if len(curr) == 4:
                    ret.append(".".join(curr))
                return
            
            for j in range(i, min(i + 3, len(s))):
                val = s[i:j + 1]
                if valid(val):
                    curr.append(val)
                    backtrack(j + 1, curr)
                    curr.pop()
        backtrack(0,[])
        return ret
