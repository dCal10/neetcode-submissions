class Solution:
    def canJump(self, nums: List[int]) -> bool:
        maxx = 0
        n = len(nums)
        for index, val in enumerate(nums):
            if index > maxx:
                return False
            maxx = max(maxx, index + val)
            if maxx >= (n - 1):
                return True
        return True