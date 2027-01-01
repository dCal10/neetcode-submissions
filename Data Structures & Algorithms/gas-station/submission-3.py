class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        #first iteration
        startIndex = 0
        summ = 0
        for index, (g, c) in enumerate(zip(gas, cost)):
            diff = g - c
            summ += diff
            if summ < 0:
                if index == (n - 1):
                    return -1
                startIndex = index + 1
                summ = 0
        #second iteration round the loop
        for index, (g, c) in enumerate(zip(gas, cost)):
            diff = g - c
            if index == startIndex:
                return startIndex
            summ += diff
            if summ < 0:
                return -1
        return 0


        
