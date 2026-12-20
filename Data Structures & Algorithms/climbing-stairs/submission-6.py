class Solution:
    def climbStairs(self, n: int) -> int:
        # at each point, you have 2 choices 
        # dp[i] = dp[i-1] + dp[i-2]
        # base case dp[1] = 1
        # dp[2] = 1 and 2 , 2 
        # dp[0] = 0 
        # dp[3] = 2 + 1 ; 1 + 2 ; 1 + 1 + 1 

        dp = [0]*(n+1)

        if n <= 2:
            return n

        dp[1] = 1 
        dp[2] = 2 

        for i in range(3, n+1):
            dp[i] = dp[i-1] + dp[i-2]

        return dp[n]



