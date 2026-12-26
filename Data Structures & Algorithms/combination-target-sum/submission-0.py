class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        #base cases: 0, -, index >= n
        res, sol = [], []
        n = len(nums)
        def backtrack(remaining: int, index: int) -> None:
            if index >= n or remaining < 0:
                return
            if remaining == 0:
                res.append(sol[:])
                return
            backtrack(remaining, index + 1)
            sol.append(nums[index])
            backtrack(remaining - nums[index], index)
            sol.pop()
        backtrack(target, 0)
        return res