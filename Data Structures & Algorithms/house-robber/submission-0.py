class Solution:
    def rob(self, nums: List[int]) -> int:
        #nums[i] represents the amount of money the ith house has
        # the ith house is the neighbour of i-1th and i+1th house 
        # cannot rob adjacent houses 
        # max amount of money we can rob without alerting the police 
        # dp[i] = max(dp[i-1], nums[i] + dp[i-2])
        
        memo = {}

        def dfs(i:int)-> int:
            if i < 0:
                return 0 
            if i in memo:
                return memo[i]

            memo[i] = max(dfs(i-1), nums[i] + dfs(i-2))

            return memo[i]

        return dfs(len(nums)-1)