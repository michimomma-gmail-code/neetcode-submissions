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

        return dp2


