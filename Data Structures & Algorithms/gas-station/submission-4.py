class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) - sum(cost) < 0:
            return -1
        n = len(gas)
        #first iteration
        startIndex = 0
        summ = 0
        for index, (g, c) in enumerate(zip(gas, cost)):
            diff = g - c
            summ += diff
            if summ < 0:
                startIndex = index + 1
                summ = 0
        #second iteration round the loop
        return startIndex