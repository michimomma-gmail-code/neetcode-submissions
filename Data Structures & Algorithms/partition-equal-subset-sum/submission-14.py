class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums) 
        if total % 2 != 0:
            return False

        target = total // 2 

        dp = [False] * (target + 1)
        dp[0] = True
        for num in nums:
            for i in range(len(dp) -1, num - 1, -1):
#                print("i = ", i, " num = ", num)
                if dp[i-num]:
                    dp[i] = True

#        print(dp)
        return dp[target]