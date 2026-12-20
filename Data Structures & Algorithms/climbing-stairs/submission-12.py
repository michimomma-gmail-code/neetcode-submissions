class Solution:
    def climbStairs(self, n: int) -> int:
        # dp[i] = dp[i - 1] + dp[i - 2]
        #dp = [0] * (n + 1)
        dp0 = 1
        dp1 = 1
        if n == 1:
            return dp1
            
        for i in range(2, n + 1):
            dp2 = dp0 + dp1
            dp1, dp0 = dp2, dp1

        return dp2