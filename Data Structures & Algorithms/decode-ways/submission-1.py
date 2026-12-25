class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        def twoLettersValid(index: int) -> bool:
            if index + 1 < n and 1 <= int(s[index: index + 2]) <= 26:
                return True
            return False
        lastCt, secLastCt = 1, 0
        for i in range(n-1, -1, -1):
            char = s[i]
            if char == '0':
                lastCt, secLastCt = 0, lastCt
                continue
            if not twoLettersValid(i):
                secLastCt = 0
            lastCt, secLastCt = lastCt + secLastCt, lastCt
        return lastCt