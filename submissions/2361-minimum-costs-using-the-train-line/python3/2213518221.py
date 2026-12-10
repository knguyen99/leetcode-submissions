class Solution:
    def minimumCosts(self, regular: list[int], express: list[int], expressCost: int) -> list[int]:
        ret = []

        reg = 0
        exp = expressCost
        for i in range(len(regular)):
            next_reg = regular[i] + min(reg, exp)
            next_exp = express[i] + min(reg + expressCost, exp)
            ret.append(min(next_reg, next_exp))
            reg = next_reg
            exp = next_exp
        return ret

