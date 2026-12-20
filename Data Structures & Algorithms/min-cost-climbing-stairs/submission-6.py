from functools import cache

class Solution:

    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # cost i is the cost of taking a step from ith floor of a staircase
        # then we can step to i+1 or i+2
        # we can either start at index 0 , 1 

        # then we can go backwards 

        # start from the end , and keep track of the min path? 

        # dp[i] -> minimum cost to reach the top starting at i 
        # dp[i] = cost[i] + min(dp[i+1] , dp[i+2])
        n = len(cost)

        @cache  
        def dfs(i:int) ->int:
            if i >= n:
                return 0 
            return cost[i] + min(dfs(i+1) ,dfs(i+2))

        return min(dfs(0), dfs(1))
