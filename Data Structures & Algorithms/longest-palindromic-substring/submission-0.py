class Solution:
    def longestPalindrome(self, s: str) -> str:
        start, end = 0, 1
        n = len(s)
        #case odd palindromes
        def findLongestRangeGivenAvgIndices(leftAvgIdx, rightAvgIdx = None):
            nonlocal start, end
            if not rightAvgIdx:
                rightAvgIdx = leftAvgIdx 
            for diff in range(n):
                if leftAvgIdx - diff < 0 or rightAvgIdx + diff >= n:
                    break
                if s[leftAvgIdx-diff] != s[rightAvgIdx + diff]:
                    break
                if (rightAvgIdx + 2 * diff - leftAvgIdx + 1) > (end - start):
                    start, end = leftAvgIdx - diff, rightAvgIdx + diff + 1
        for avgIndex in range(0, n):
            findLongestRangeGivenAvgIndices(avgIndex)
        for i in range(0, n - 1):
            findLongestRangeGivenAvgIndices(i, i + 1)
        return s[start:end]
            
                
        

        
        