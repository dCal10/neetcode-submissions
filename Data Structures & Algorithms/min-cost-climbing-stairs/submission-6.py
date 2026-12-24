class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        prev, curr = cost[0], cost[1]

        for i in range(2, n):
            prev, curr = curr, cost[i] + min(prev, curr)


        return min(prev, curr)