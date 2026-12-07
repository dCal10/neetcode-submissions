class DSU:
    def __init__(self, n):
        self.parents = list(range(n))
        self.sizes = [1] * (n)
    def find(self, n):
        if self.parents[n] != n:
            self.parents[n] = self.find(self.parents[n])
        return self.parents[n]
        
    def union(self, u, v):
        pu, pv = self.find(u), self.find(v)
        if pu == pv:
            return
        if self.sizes[pv] > self.sizes[pu]:
            pu, pv = pv, pu
        self.sizes[pu] += self.sizes[pv]
        self.parents[pv] = pu
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n - 1 != len(edges):
            return False
        ds = DSU(n)
        for u, v in edges:
            ds.union(u, v)
        og = ds.find(0)
        for i in range(n):
            if og != ds.find(i):
                return False
        return True
        