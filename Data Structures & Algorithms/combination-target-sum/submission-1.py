class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        #base cases: 0, -, index >= n
        res, sol = [], []
        n = len(nums)
        nums.sort()
        def backtrack(remaining: int, index: int) -> None:
            if remaining == 0:
                res.append(sol[:])
                return
            for j in range(index, n):
                if remaining - nums[j] < 0:
                    return
                sol.append(nums[j])
                backtrack(remaining - nums[j], j)
                sol.pop()
        backtrack(target, 0)
        return res