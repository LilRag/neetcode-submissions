class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # cost i is the cost of takingf a step from ith floor of a staircase 
        # we can either step to i+1th or i+2th  
        n = len(cost)

        for i in range(2, n):
            cost[i] += min(cost[i-1] , cost[i-2])
        

        return min(cost[n-1], cost[n-2])