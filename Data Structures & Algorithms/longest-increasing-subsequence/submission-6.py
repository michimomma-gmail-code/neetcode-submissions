class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)

        for r in range(len(nums)):

            temp = 1
            for l in range(0, r):
                if nums[l] < nums[r]:
                    temp = max(temp, dp[l] + 1)
            dp[r] = temp

        return max(dp)