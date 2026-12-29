class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res, sol = [], []
        def backtrack(index: int) -> None:
            if index == len(nums):
                res.append(sol[:])
                return
            sol.append(nums[index])
            backtrack(index + 1)
            sol.pop()
            while index + 1 < len(nums) and nums[index + 1] == nums[index]:
                index += 1
            backtrack(index + 1)
        
        backtrack(0)
        return res