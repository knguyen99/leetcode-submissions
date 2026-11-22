class Solution:
    def minimizeError(self, prices: list[str], target: int) -> str:
        
        minsum = 0
        maxsum = 0
        errors = []
        for price in prices:
            p = float(price)
            f = floor(p)
            c = ceil(p)
            minsum += f
            maxsum += c
            errors.append([p - f, c - p])
        
        if target > maxsum or target < minsum:
            return "-1"
        
        ceils = target - minsum
        
        errors.sort()

        ret = sum( x[0] for x in errors[:-ceils]) + sum(x[1] for x in errors[-ceils:])

        return "{:.3f}".format(ret)
