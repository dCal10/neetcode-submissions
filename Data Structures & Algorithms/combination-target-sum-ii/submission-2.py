class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        print(candidates)
        res, sol = [], []
        n = len(candidates)
        def backtrack(index: int, remaining: int):
        
            #print(sol)
            if remaining == 0:
                res.append(sol[:])
                return
            if remaining < 0:
                return
            prev = None
            for i in range(index, n): 
                curr = candidates[i]
                #if remaining - curr < 0:
                    #return
                if prev and prev == curr:
                    continue
                prev = curr
                sol.append(curr)
                backtrack(i+1, remaining - curr)
                sol.pop()
                


        backtrack(0, target)
        return res
        