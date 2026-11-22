
class Solution:
    def findSmallestRegion(self, regions: list[list[str]], region1: str, region2: str) -> str:
        
        parents = {}

        for region in regions:
            for child in region[1:]:
                parents[child] = region[0]
        
        seen = set([region1])
        
        while region1 in parents:
            seen.add(parents[region1])
            region1 = parents[region1]
        
        while region2 in parents:
            if region2 in seen:
                return region2
            region2 = parents[region2]
        return region2