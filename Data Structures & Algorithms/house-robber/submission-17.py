class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return nums[0]
        
#        dp = [0] * (len(nums))

#        dp[0] = nums[0]
        dp0 = 0
        dp1 = nums[0]

        for i in range(1, len(nums)):
            dp2 = max(dp1, nums[i] + dp0)
            dp1, dp0 = dp2, dp1

            # if i == 1:
            #     dp[i] = max(dp[i - 1], nums[i])
            # else:
            #     dp[i] = max(dp[i - 1], nums[i] + dp[i - 2])

        return dp2


