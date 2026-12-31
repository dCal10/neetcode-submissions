class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxx, currSum = None, None

        for index, val in enumerate(nums):
            #case 1: update curr to be one element
            if (not currSum) or (currSum + val) < val:
                currSum = val

            #case 2: tack on element to curr
            else:
                currSum += val
        
            #check max
            if (not maxx) or currSum > maxx:
                maxx = currSum
               
        return maxx