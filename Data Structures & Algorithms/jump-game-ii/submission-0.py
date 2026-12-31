class Solution:
    def jump(self, nums: List[int]) -> int:
        index = 0
        jumps = 0
        jumpVal = 0
        maxIndexReach = 0

        while (maxIndexReach < len(nums) - 1):
            jumps += 1
            newIndex, newMaxIndex = 0, 0
            for i in range(index, maxIndexReach + 1):
                if (nums[i] + i) >= newMaxIndex:
                    newMaxIndex = nums[i] + i
                    newIndex = i
            
            index = newIndex
            maxIndexReach = newMaxIndex


        return jumps
        