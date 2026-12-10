class DSU:
    def __init__(self,n):
        self.root = list(range(n+1))
        self.rank = [1] * (n + 1)
        self.n = n
    
    def find(self, i):
        if self.root[i] != i:
            self.root[i] = self.find(self.root[i])
        return self.root[i]
    
    def union(self, roota, rootb):
        if self.rank[roota] > self.rank[rootb]:
            self.root[rootb] = roota
            self.rank[roota] += self.rank[rootb]
        else:
            self.root[roota] = rootb
            self.rank[rootb] += self.rank[roota]
    
class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        dsu = DSU(len(edges))

        for a,b in edges:
            roota = dsu.find(a)
            rootb = dsu.find(b)
            if roota == rootb:
                return [a,b]
            dsu.union(roota,rootb)
        