class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        used = set()
        res, sol = [], []
        def backtrack():
            if len(sol) == len(nums):
                print(sol)
                res.append(sol[:])
                return
            for num in nums:
                if num in used:
                    continue
                used.add(num)
                sol.append(num)
                backtrack()
                used.remove(num)
                sol.pop()
        backtrack()
        return res
                